---
name: t3-condense
description: Condense a long T3 Code thread into a written checkpoint, a searchable record of its history, and a fresh provider session that continues in the same thread. Use when the user asks to condense, compact, or reset this thread. Run it only on the user's request, never on your own.
---

# T3 Condense

A condense replaces the provider's `/compact`. The **checkpoint** is a Markdown file you write: what the next session needs in order to continue. The **record** is the thread's whole history as plain text, exported from T3 Code's own store, which the next session searches with `rg` for anything the checkpoint leaves out. Both live in `~/.t3-condense/<thread-id>/`, numbered per condense. The next session starts with nothing but the message you send in step 5, so whatever is in neither file is gone.

Text after `$t3-condense` names extra things the user wants kept in view.

## Steps

1. **Identify the thread.** Run:

   ```bash
   echo "thread=$T3CODE_THREAD_ID"
   pwd; git rev-parse --show-toplevel && git rev-parse --short HEAD && git status --short --branch
   ```

   The status's first line names the branch and how far it is ahead of or behind its upstream. `HEAD (no branch)` means a detached HEAD: use the commit in the branch's place from here on. A failed `git` command means there is no repository: use the working directory as the worktree and leave git out of the checkpoint and the message.

   An empty `thread` means the shell was not given the ID: take `parentThreadId` from `orchestrator_capabilities`. Then `t3_thread_read` the thread ID with `limit: 1`. The thread is verified when the read succeeds, shows an `activeRunId`, and its `worktreePath`, when it has one, contains the working directory. If it is not verified, say what failed and stop. Send nothing.

   A fresh session cannot reach this session's background commands or subagents. If one is still running, tell the user and stop.

   A message already queued in this thread would run in this session after the checkpoint is written, so its work would be in neither file. `t3_queue` `list` this thread. If anything is queued, tell the user what is waiting and stop.

2. **Export the record.** Run `python3 scripts/export_record.py --thread-id <thread-id>` from this skill's directory. It prints the `record:` path and the `checkpoint:` path to write next. If it fails, go to [Failure](#failure).

3. **Write the checkpoint** at the printed path, under these headings in this order. Quote the user's own words wherever a paraphrase could change what the next session does.

   - **Goal**: the original request, and any later change to it.
   - **User constraints**: every standing instruction, in the user's exact words.
   - **Keep in view**: the text after `$t3-condense`, verbatim. Omit when there is none.
   - **Decisions**: each one with its reason.
   - **Rejected approaches**: each one with why it was rejected.
   - **State**: the worktree path, the branch, each commit this session made, and every uncommitted file, all from step 1's output. For any other fact about a branch, a checkout or a machine, run the command that shows it now, or say when it was last checked.
   - **Verification run**: each command or check and its result, then every gap or caveat already reported as untested.
   - **Done**: finished work.
   - **Pending**: work started or agreed and not finished.
   - **Open questions**: what waits on the user, including every approval not yet given. Write each one as the complete text the user should see, and for a decision or approval put what makes it necessary, what each answer would do, and your recommendation inside that text.
   - **Next action**: the one concrete action the next session takes first. When everything left waits on the user, that action is to ask the first open question again. If the next action depends on a skill or attachment, name it and give its exact path or link so the fresh session can reopen it.

   When an earlier checkpoint in this thread's directory started this session, carry forward everything in it that still holds.

4. **Read the whole checkpoint back** from disk, first line to last, with no offset or limit. It passes when the branch matches step 1, every piece of work sits under exactly one of Done or Pending, and Next action is a single action. Fix and re-read until it passes.

5. **Send once.** Call `t3_thread_send` with this thread's ID, `mode: "queue"`, `freshContext: true`, and this message with the paths filled in as absolute paths:

   ```text
   Continue this thread from a t3-condense checkpoint. The previous session of this same thread wrote it at the user's request, then started you as a fresh session. You know nothing of the earlier work except what these two files hold.

   Checkpoint: <checkpoint path>
   Record: <record path>

   1. Read the checkpoint in full.
   2. Inspect the current state with `git status` and `git diff HEAD` in <worktree path>. The branch should be <branch>.
   3. Before your first reply, list the record's last messages with `rg -n '^=====\[ \d+ \| (user|assistant)' <record path> | tail -8`, and read the last assistant reply that comes before the condense request. Where it and the checkpoint differ, the record is right.
   4. Before you rely on any other earlier work, search the record: `rg -n '<term>' <record path>`, then read around the hit. The record holds the whole thread, earlier sessions included.
   5. Continue from the checkpoint's Next action. Everything under Open questions still waits on the user. When you ask an open question, use the checkpoint's wording, and say separately what has changed since it was written.
   6. Invoke t3-condense again only when the user asks.
   ```

6. **Check the queue again.** `t3_queue` `list` this thread. If any message sits ahead of the run the send returned, it arrived during the condense and would run in this session after the checkpoint: `cancel` the send's run, tell the user what arrived, and stop.

7. **End the turn**: the fresh session starts when this turn ends. Reply with the two paths and one line saying a fresh session is queued.

## Failure

A failed export or send ends the condense. Report the error and the checkpoint path, and leave the thread in its current session. Offer `/compact` only as the user's choice, never as a fallback you take.

- **Export failed**: still write the checkpoint, at `~/.t3-condense/<thread-id>/checkpoint-NNN.md` with the next unused three-digit number, then report. Send nothing, because a fresh session without a record cannot recover details.
- **Send failed**: `t3_queue` `list` this thread first. A queued run holding the message means the send went through, so continue at step 6. Otherwise report the checkpoint path, the record path, and the error.
