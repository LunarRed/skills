#!/usr/bin/env python3
"""List the side chats of a T3 Code thread's main thread.

T3 Code's thread listings hide side chats, so this script finds them in T3 Code's
own store: every thread forked from the main thread has a fork record there, and
only a side chat carries the sideChat marker. The store is opened read-only.
"""

import argparse
import json
import os
import sqlite3
import sys
from pathlib import Path

STORE = "userdata/statev2.sqlite"
THREAD = (
    "SELECT thread_id, title, archived_at, deleted_at, payload_json "
    "FROM orchestration_v2_projection_threads WHERE thread_id = ?"
)
# Every fork of a thread, side chat or ordinary fork, has one fork record, oldest first.
# A target with no thread row comes back with a thread_id of NULL.
FORKS = (
    "SELECT f.target_thread_id, t.thread_id, t.title, t.archived_at, t.deleted_at, "
    "t.payload_json FROM orchestration_v2_projection_context_transfers f "
    "LEFT JOIN orchestration_v2_projection_threads t ON t.thread_id = f.target_thread_id "
    "WHERE f.type = 'fork' AND f.source_thread_id = ? ORDER BY f.rowid"
)
CHANGED = "T3 Code has changed how it stores threads."


def fail(message):
    print(f"list_side_chats: {message}", file=sys.stderr)
    sys.exit(1)


def lineage(thread_id, payload_json):
    try:
        payload = json.loads(payload_json)
    except (TypeError, ValueError):
        payload = None
    found = payload.get("lineage") if isinstance(payload, dict) else None
    # sideChat is absent on every thread that is not a side chat, so only
    # parentThreadId, which every thread has, shows the layout is still the same.
    # When sideChat is present, it must be true or false.
    if not isinstance(found, dict) or "parentThreadId" not in found:
        fail(
            f"thread {thread_id} has no lineage with a parentThreadId in T3 Code's store. "
            + CHANGED
        )
    if "sideChat" in found and not isinstance(found["sideChat"], bool):
        fail(f"thread {thread_id} has a sideChat marker that is not true or false. " + CHANGED)
    return found


def one_line(title):
    # A title can hold line breaks, which would break the one-line-per-thread output.
    return " ".join((title or "").split())


def plural(count, noun):
    return f"{count} {noun}" if count == 1 else f"{count} {noun}s"


def main():
    # Thread titles hold emoji, which a Windows console cannot encode by default.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--thread-id",
        default=os.environ.get("T3CODE_THREAD_ID") or None,
        help="the thread to start from (default: $T3CODE_THREAD_ID)",
    )
    start_id = parser.parse_args().thread_id
    if not start_id:
        fail(
            "no thread ID. Pass --thread-id, or run inside a T3 Code thread that sets "
            "T3CODE_THREAD_ID."
        )

    store = os.path.join(os.path.expanduser(os.environ.get("T3CODE_HOME") or "~/.t3"), STORE)
    try:
        # as_uri escapes the path, so a "#" or "?" in it cannot cut off the read-only mode.
        uri = f"{Path(store).absolute().as_uri()}?mode=ro"
        connection = sqlite3.connect(uri, uri=True, timeout=10)
        try:
            start = connection.execute(THREAD, (start_id,)).fetchone()
            if start is None:
                # A deleted thread keeps its row, so a missing row is never a deleted thread.
                fail(
                    f"T3 Code's store at {store} has no thread {start_id}, so the thread "
                    f"belongs to another machine's T3 Code or {CHANGED}"
                )
            if start[3]:
                fail(f"thread {start_id} was deleted.")
            main_row = start
            start_lineage = lineage(start_id, start[4])
            if start_lineage.get("sideChat") is True:
                parent_id = start_lineage["parentThreadId"]
                # T3 Code allows no side chat of a side chat, so one level up is the main thread.
                main_row = connection.execute(THREAD, (parent_id,)).fetchone()
                if main_row is None:
                    fail(
                        f"side chat {start_id} has a parent {parent_id} with no thread row. "
                        + CHANGED
                    )
                if main_row[3]:
                    fail(f"the main thread {parent_id} of side chat {start_id} was deleted.")
                lineage(parent_id, main_row[4])
            main_id = main_row[0]
            forks = connection.execute(FORKS, (main_id,)).fetchall()
        finally:
            connection.close()
    except (sqlite3.Error, ValueError) as error:
        fail(f"could not read T3 Code's threads at {store}: {error}")

    lines = [f"{main_id} | main thread | {one_line(main_row[1])}"]
    deleted = ordinary = 0
    for target_id, row_id, title, archived_at, deleted_at, payload_json in forks:
        if row_id is None:
            fail(f"fork {target_id} of thread {main_id} has no thread row. {CHANGED}")
        if deleted_at:
            deleted += 1
            continue
        found = lineage(target_id, payload_json)
        if found.get("sideChat") is not True:
            ordinary += 1
            continue
        if found["parentThreadId"] != main_id:
            fail(
                f"side chat {target_id} was forked from {main_id} but names "
                f"{found['parentThreadId']} as its parent. {CHANGED}"
            )
        label = "side chat"
        if archived_at:
            label += ", archived"
        lines.append(f"{target_id} | {label} | {one_line(title)}")

    lines.append(
        f"{plural(len(lines) - 1, 'side chat')}. "
        f"Left out: {deleted} deleted, {plural(ordinary, 'ordinary fork')}."
    )
    print("\n".join(lines))


if __name__ == "__main__":
    main()
