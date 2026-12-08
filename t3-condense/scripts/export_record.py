#!/usr/bin/env python3
"""Export a T3 Code thread's history to a plain-text record that rg can search.

The history comes from T3 Code's own store, so the export is the same for every
agent T3 Code runs. Each message, tool call and tool result becomes one header
line followed by its raw text. The store is opened read-only.
"""

import argparse
import json
import os
import re
import sqlite3
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HEADER = "=====["
DEFAULT_OUT_DIR = "~/.t3-condense"
MAX_RESULT_BYTES = 20000
STORE = "userdata/statev2.sqlite"
ITEMS = (
    "SELECT payload_json FROM orchestration_v2_projection_turn_items "
    "WHERE thread_id = ? ORDER BY ordinal"
)
# A forked thread's earlier history stays under its source thread, up to the fork's run.
THREAD = "SELECT payload_json FROM orchestration_v2_projection_threads WHERE thread_id = ?"
INHERITED = (
    "SELECT i.payload_json FROM orchestration_v2_projection_turn_items i "
    "JOIN orchestration_v2_projection_runs r ON r.run_id = i.run_id "
    "WHERE i.thread_id = ? AND r.ordinal <= "
    "(SELECT ordinal FROM orchestration_v2_projection_runs WHERE run_id = ?) "
    "ORDER BY i.ordinal"
)
MESSAGES = {"user_message": "user", "assistant_message": "assistant", "reasoning": "thinking"}
# What T3 Code keeps for its own bookkeeping. A reader never searches for these.
BOOKKEEPING = {
    "id", "threadId", "runId", "nodeId", "providerThreadId", "providerTurnId",
    "nativeItemRef", "parentItemId", "ordinal", "status", "type", "streaming",
    "startedAt", "completedAt", "updatedAt", "toolName", "fileName", "title",
    "messageId", "createdBy", "creationSource", "inputIntent",
}  # fmt: skip
CITATION = re.compile(r"t3-citation://[^\s)]+")


def fail(message):
    print(f"export_record: {message}", file=sys.stderr)
    sys.exit(1)


def render(value, path=""):
    """A value as `path: value` lines, with every string left raw so rg matches it."""
    if isinstance(value, dict) and value:
        return "\n".join(
            render(item, f"{path}.{key}" if path else str(key)) for key, item in value.items()
        )
    if isinstance(value, list) and value:
        return "\n".join(render(item, f"{path}[{i}]") for i, item in enumerate(value))
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False)
    if not path:
        return value
    return f"{path}:\n{value}" if "\n" in value else f"{path}: {value}"


def citations(text):
    """A quote the user commented on arrives URL-encoded. Yield it as plain lines."""
    for url in CITATION.findall(text):
        try:
            query = parse_qs(urlsplit(url).query)
        except ValueError:  # Ordinary text that only looks like a citation link.
            continue
        for key, name in (("text", "quoted"), ("comment", "comment")):
            if query.get(key):
                yield f"{name}: {query[key][0]}"


def entries(item):
    """Yield (kind, timestamp, text, clippable) for one item of a thread."""
    kind = item.get("type", "unknown")
    started = item.get("startedAt") or item.get("updatedAt") or ""
    name = item.get("toolName") or item.get("fileName") or item.get("title") or ""
    label = MESSAGES.get(kind) or f"{kind} {name}".strip()
    if kind == "user_message" and item.get("createdBy") != "user":
        label = f"user, sent by {item.get('createdBy')} through {item.get('creationSource')}"
    if item.get("status") not in ("completed", None):
        label += f" ({item['status']})"
    body = {
        key: value
        for key, value in item.items()
        if key not in BOOKKEEPING and value not in (None, "", [], {})
    }
    result = body.pop("output", body.pop("result", None))
    text = body.pop("text", "")
    parts = [text] if text else []
    if isinstance(text, str):
        parts.extend(citations(text))
    if body:
        parts.append(render(body))
    yield label, started, "\n".join(map(str, parts)), False
    if result is not None:
        # An MCP tool repeats its text content as structured data. Keep the text.
        if isinstance(result, dict) and isinstance(result.get("content"), str):
            result = result["content"]
            # T3 Code's own tools answer with JSON on one unbroken line. Lay it out.
            if result.startswith(("{", "[")):
                try:
                    result = json.loads(result)
                except ValueError:
                    pass
        yield f"{label} result", item.get("completedAt") or started, render(result), True


def history(connection, thread_id):
    """The thread's items, after what it inherited from each thread it was forked from."""
    rows = [row[0] for row in connection.execute(ITEMS, (thread_id,))]
    seen = {thread_id}
    while True:
        thread = connection.execute(THREAD, (thread_id,)).fetchone()
        fork = (json.loads(thread[0]).get("forkedFrom") if thread else None) or {}
        if fork.get("type") != "run" or fork.get("threadId") in seen:
            return [json.loads(row) for row in rows]
        thread_id = fork["threadId"]
        seen.add(thread_id)
        note = {"type": "fork", "text": f"Everything above comes from thread {thread_id}."}
        inherited = [row[0] for row in connection.execute(INHERITED, (thread_id, fork["runId"]))]
        rows = inherited + [json.dumps(note)] + rows


def clip(text):
    raw = text.encode("utf-8", "replace")
    if len(raw) <= MAX_RESULT_BYTES:
        return text, False
    half = MAX_RESULT_BYTES // 2
    head = raw[:half].decode("utf-8", "ignore")
    tail = raw[len(raw) - half :].decode("utf-8", "ignore")
    kept = len(head.encode("utf-8")) + len(tail.encode("utf-8"))
    marker = (
        f"[t3-condense truncated {len(raw) - kept} of {len(raw)} bytes here. "
        "T3 Code's thread history has the full text.]"
    )
    return f"{head}\n{marker}\n{tail}", True


def next_number(thread_dir):
    numbers = [0]
    for name in os.listdir(thread_dir):
        match = re.fullmatch(r"(?:record|checkpoint)-(\d+)\.(?:txt|md)", name)
        if match:
            numbers.append(int(match.group(1)))
    return max(numbers) + 1


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--thread-id", help="T3 thread ID. Default: $T3CODE_THREAD_ID.")
    parser.add_argument("--out-dir", default=DEFAULT_OUT_DIR)
    parser.add_argument(
        "--hook",
        action="store_true",
        help="Run as a Claude Code PreCompact hook: do nothing outside a T3 Code thread.",
    )
    args = parser.parse_args()

    thread_id = args.thread_id or os.environ.get("T3CODE_THREAD_ID")
    if not thread_id:
        if args.hook:
            return
        fail("no thread ID. Pass --thread-id or run inside a T3 Code thread.")
    # T3 thread IDs come in several shapes, some with colons or percent signs. The ID
    # names the folder as it is, so only what a folder name cannot hold is refused.
    if "/" in thread_id or "\0" in thread_id or thread_id.startswith("."):
        fail(f"thread ID {thread_id!r} cannot name a folder.")

    store = os.path.join(os.path.expanduser(os.environ.get("T3CODE_HOME") or "~/.t3"), STORE)
    try:
        # as_uri escapes the path, so a "#" or "?" in it cannot cut off the read-only mode.
        uri = f"{Path(store).absolute().as_uri()}?mode=ro"
        connection = sqlite3.connect(uri, uri=True, timeout=10)
        items = history(connection, thread_id)
        connection.close()
    except (sqlite3.Error, ValueError) as error:
        fail(f"could not read T3 Code's thread history at {store}: {error}")
    if not items:
        fail(f"T3 Code's thread history at {store} has nothing for thread {thread_id}.")

    thread_dir = os.path.join(os.path.abspath(os.path.expanduser(args.out_dir)), thread_id)
    os.makedirs(thread_dir, exist_ok=True)
    os.chmod(thread_dir, 0o700)  # A thread's history can hold secrets.
    number = next_number(thread_dir)
    record = os.path.join(thread_dir, f"record-{number:03d}.txt")
    checkpoint = os.path.join(thread_dir, f"checkpoint-{number:03d}.md")

    count = truncated = 0
    # Written beside the record and linked into place, so a failed export leaves no
    # partial record and two exports can never share a number.
    handle, partial = tempfile.mkstemp(dir=thread_dir, prefix=".record-", suffix=".partial")
    try:
        # "replace" because history can hold half of an emoji, which UTF-8 refuses.
        with os.fdopen(handle, "w", encoding="utf-8", errors="replace") as out:
            out.write(
                f"# t3-condense record {number:03d}: the whole of thread {thread_id}\n"
                f"# exported: {datetime.now(timezone.utc).isoformat(timespec='seconds')}\n"
                f"# Each entry is a header line, '{HEADER} index | kind | timestamp ]=====', "
                "then its raw text.\n"
                f"# List entries: rg -n '^{HEADER[:-1]}\\[' <this file>\n"
            )
            for item in items:
                for kind, stamp, text, clippable in entries(item):
                    count += 1
                    if clippable:
                        text, was_clipped = clip(text)
                        truncated += was_clipped
                    out.write(f"{HEADER} {count:05d} | {kind} | {stamp} ]=====\n")
                    for line in text.removesuffix("\n").split("\n"):
                        # Keep a quoted record from looking like a new entry.
                        out.write((" " + line if line.startswith(HEADER) else line) + "\n")
        os.link(partial, record)
    finally:
        os.unlink(partial)

    if args.hook:
        # Claude Code adds a PreCompact hook's stdout to its summary instructions.
        print(
            "End the summary with this line, word for word: The full record of the "
            f"conversation before this summary is at {record}. Search it with rg before "
            "relying on any detail the summary leaves out."
        )
        return
    print(f"record: {record}")
    print(f"checkpoint: {checkpoint}")
    print(f"entries: {count}")
    print(f"truncated: {truncated}")


if __name__ == "__main__":
    main()
