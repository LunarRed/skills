---
name: t3-list-side-chats
description: List the side chats of one T3 Code thread, which T3 Code's thread listing tools never return, and settle them on request. Use when the user asks to list or settle a thread's side chats, or when you need a side chat's thread ID. Settle only when the user asks.
---

# T3 List Side Chats

A **side chat** is a thread forked from a **main thread** and shown in that main thread's side panel. An **ordinary fork** is forked the same way but shows as its own thread in the sidebar. `t3_thread_list` and `t3_thread_search` never return side chats, so this skill runs a script that finds them in T3 Code's local database, from the main thread's fork records and the side chat marker on each fork. When the script cannot run, it falls back to T3 Code's tools. It is a stopgap until T3 Code's tools can list side chats, and it handles one main thread and its side chats per run.

Never write to T3 Code's database: the script only reads it, and every change goes through T3 Code's tools.

## Steps

1. **Check for a built-in way.** Search your tools for "side chat", because T3 Code loads tools on demand, and read the parameters of `t3_thread_list`. If a T3 Code tool now lists a thread's side chats, use it in place of steps 3 and 4.

2. **Pick the start thread**: the thread the user named, else this thread. For a named thread, take the ID from the link or ID the user gave. In a `t3-thread://v2/<environmentId>/<threadId>` link, use both IDs as written, even with colons or percent signs, and keep the `environmentId`, because it names the machine the thread is on. A `t3-thread://v1/<threadId>` link names no machine. A web link ends `/threads/<environmentId>/<threadId>`, with both parts percent-encoded, so decode them. Remove a `thread_` prefix only from an ID copied from a `t3-context://` link. Pass every ID exactly as given, including ones like `mcp:launch:<hex>`. When the user gave only a title, find it with `t3_thread_search` or `t3_thread_list`, and ask the user when more than one thread matches.

3. **Find the side chats with the script.** Try it first for every start thread. Run it from this skill's directory, the folder that holds this `SKILL.md` and its `scripts` folder. On Windows, use `py -3` in place of `python3`, or `python` when `py` is missing.

   ```bash
   python3 scripts/list_side_chats.py --thread-id "<thread id>"
   ```

   For this thread, leave out `--thread-id`, and the script reads the ID from `T3CODE_THREAD_ID`. When the script says the ID is missing, take `parentThreadId` from `orchestrator_capabilities` and pass it. The fallback gets this thread's ID the same way: from `T3CODE_THREAD_ID`, or from `orchestrator_capabilities` when that is empty.

   The start thread may be the main thread or one of its side chats; the script finds the main thread either way. It prints `<thread id> | <label> | <title>` for the main thread, then for each side chat, then a summary line counting the deleted threads and ordinary forks it left out. Keep the `side chat` lines, archived or not, and the counts for the report. `0 side chats.` means the main thread has none: tell the user so, give the left-out counts, and stop.

4. **Fall back to T3 Code's tools** only when Python is missing or the script exits with an error. Python is missing when the shell answered that the launcher command was not found when you ran it: `python3`, or on Windows both `py -3` and `python`. Tell the user you used the fallback and why, quoting the script's error when there was one.

   When the script's error says the thread is not in this machine's store, or `t3_thread_transfer` answers `thread_not_found` for the start thread, the thread is on another machine. Use the link's `environmentId` when the user gave a link with one. Otherwise get the machines from `t3_environment_links` and repeat the `t3_thread_transfer` call below with each machine's `environmentId` until one finds the thread. Pass that `environmentId` on every later tool call for this thread and its side chats.

   Call `t3_thread_transfer` with `action: "status"` and the start thread's ID. Only the **fork transfers** matter: those whose `id` starts with `context-transfer:type:fork:`. The answer holds every transfer the thread ever took part in, mostly subagent transfers, so on a busy thread it can be far too large to read. When your harness saved it to a file, filter that file for the fork transfers with a command instead of reading it. When the answer was cut off, tell the user it was too large to read and stop: report only from a complete list.

   When no fork transfer has the start thread as its `targetThreadId`, the start thread is the main thread. Otherwise the start thread is itself a fork, so label it with the method below. When it is archived, the method cannot tell what it is: tell the user the main thread could not be established, ask them to name it, and stop. A side chat's main thread is that transfer's `sourceThreadId`: call `t3_thread_transfer` again on it. An ordinary fork is its own main thread.

   The candidates are the `targetThreadId` of every fork transfer whose `sourceThreadId` is the main thread, whatever its `status` (`consumed`, `pending` or `superseded`): every fork, side chats and ordinary forks alike. When any transfer's `id` does not start with `context-transfer:type:`, T3 Code changed the format: say so and stop. When there are no candidates, the main thread has no side chats: say so and stop. Label each candidate with `t3_thread_read`, `limit: 1` and `runLimit: 1`:

   - `thread_not_found` means the candidate was deleted. Ignore the error's hint to look on a linked machine, because a fork lives on its main thread's machine.
   - `archived: true` means it cannot be told apart. Report it as "archived fork, possibly a side chat".
   - Otherwise call `t3_thread_list` with `titleContains` set to its title, or to the title's first 200 characters when it is longer, `includeSubagents: true`, and its `projectId`, passing each `nextCursor` back as `cursor` until the candidate's ID appears or the pages run out. Present means ordinary fork. Absent means side chat. When a `t3_thread_list` call fails, report the candidate as a fork that could not be checked, never as a side chat.

5. **Report.** Read the main thread and each side chat with `t3_thread_read`, `limit: 1` and `runLimit: 1`, reusing any read already made in step 4. Name every thread by its `link` exactly as returned: first the main thread, then each side chat with whether it is settled, the thread's own `status` rather than a run's, and when it was created (`createdAt`). `t3_thread_read` is the authority on settled. Say how many deleted threads and ordinary forks you left out.

## Settling

Settle only when the user asks; listing changes nothing.

Settle the side chats one at a time with `t3_thread_organize`, `action: "settle"`, and the side chat's `threadId`. Skip a side chat that is already settled, is archived, or has never run (`runCount` 0, an unused draft).

Let T3 Code judge whether a side chat is busy. It refuses to settle a thread that is running, is waiting on an approval or a question, has a queued message, or is running background work, and its error gives the reason. Record that side chat with the reason, leave its work as it is, and carry on with the rest. Never stop a run, answer a pending question, or cancel a queued message to make a settle go through.

When you are running inside one of the side chats and the request covers it, as "settle all of them" does, settle it too. T3 Code only schedules that settle for the end of your turn, and a failed turn or a queued message leaves the side chat active. In your reply, report that side chat as scheduled to settle when your turn ends unless the turn fails or a message is queued, and keep it out of the side chats you settled. Settle side chats only; the main thread and ordinary forks stay as they are.

Finish by reporting which side chats you settled, which you skipped and why, and which T3 Code refused, with its reason.
