# Agent Skills

My personal AI agent skills for Claude Code, Codex, and other tools that support the open Agent Skills format.

This repository is the source of truth for the skills I use across projects and machines. Each skill is focused on one job, stored as ordinary files, and designed to be easy to inspect, customize, and change.

## Available skills

### [`as-me`](./as-me)

Drafts and revises anything I will send as myself, including messages in any app, email, pull request text, commit text, and documents I sign.

- Codex invocation, `$as-me`
- Claude Code invocation, `/as-me`
- Automatic invocation, ask the agent to write something in my voice

The skill includes a platform-neutral messaging register built from my edits of earlier drafts. It loads that reference only for messaging apps and other casual colleague messages. The wording is anonymous and portable, but the configured voice and outcomes remain mine.

### [`bottom-line`](./bottom-line)

Turns a work update or the previous reply into a briefing I can act on. It gives me the verdict, the evidence behind it, and what I should do next. It explains each decision so I can make it without reading the earlier messages.

- Codex invocation, `$bottom-line`
- Claude Code invocation, `/bottom-line`
- Automatic invocation, ask for the bottom line on a work update or report

### [`code-review`](./code-review)

A copy of Claude Code's built-in `/code-review` (version 2.1.336) for Codex, Antigravity, and other agents that lack it. It reviews the current branch, or a pull request, branch, or path, for correctness bugs and broken `AGENTS.md` or `CLAUDE.md` rules, at the same five levels, with the same angles, severities, and finding caps. Low is one quick pass, medium and high run four checks, xhigh adds two more and a sweep for missed bugs, and max runs the checks in subagents and confirms each finding. It only reports: it has no `--fix` or `--comment`, and it never edits, posts, or commits.

- Codex invocation, `$code-review [low|medium|high|xhigh|max] [<pr#>|<branch>|<path>] [--max-findings <n>|all]`
- Automatic invocation, ask the agent to review your changes or a pull request

It is linked only into `~/.agents/skills`, never `~/.claude/skills`, so Claude sessions keep the real built-in.

### [`have-opus-do-it`](./have-opus-do-it)

Does an agreed task, whether a code change, research, drafting, file wrangling, or analysis, through subagents running the newest Opus model, directed, reviewed, and supervised by whichever model is running my session, so that model's token allowance goes to judgment instead of keystrokes. I do the analysis and planning in normal conversation, then invoke this at the doing moment. Subagents produce the deliverable, the session model reviews it, and irreversible actions such as committing, sending, or publishing stay with me.

If the task is not yet agreed, the skill makes the session model confirm its scope before any subagent runs. The skill never names an Opus version. It dispatches through the harness's `opus` alias, which resolves to the current Opus, so a new Opus release needs no edit here. In a harness that delegates across vendors, such as T3 Code, a non-Claude session model routes the dispatch to Claude's newest Opus.

- Codex invocation, `$have-opus-do-it`
- Claude Code invocation, `/have-opus-do-it`
- Automatic invocation, ask the agent to have Opus do, build, or handle something

### [`have-sol-do-it`](./have-sol-do-it)

The same workflow as `have-opus-do-it`, with OpenAI's newest Sol model as the worker instead of Opus. The two files are kept as separate copies on purpose, so each can carry instructions for the quirks of its own model family. Sol is reachable from Codex and from T3 Code's cross-vendor delegation; plain Claude Code has no route to it, and the skill says so rather than substituting a model.

- Codex invocation, `$have-sol-do-it`
- Claude Code invocation, `/have-sol-do-it`
- Automatic invocation, ask the agent to have Sol do, build, or handle something

### [`home-thread-setup`](./home-thread-setup)

Creates a private status page for a project and records its home thread, the T3 Code thread running Claude where I keep track of the project. The status page lists the project's tasks and what each thread working on them is doing or waiting on. Setup can also pin and rename the home thread, and it ends with a first refresh so the page opens with data.

- Claude Code invocation, `/home-thread-setup`
- Automatic invocation, ask the agent to set up a home thread or create a status page for this project

It runs only in a Claude thread in T3 Code that has Claude Code's built-in Artifact tools. Both skills stop with a plain message in any other thread.

### [`home-thread-update`](./home-thread-update)

Refreshes the status page by hand. In the home thread, it reads every thread of the project on every machine, skipping threads I've settled, sorts each into a phase (waiting on me, blocked, coding, testing, monitoring, done, or unknown when a machine did not answer), groups threads by ticket, and writes one snapshot that the page renders. It re-reads only threads that changed or could not be read last time, and keeps the rest. It never republishes the page and never runs on a schedule.

- Claude Code invocation, `/home-thread-update`
- Automatic invocation, ask the agent to refresh or update this project's status page

Like setup, it runs only in a Claude thread in T3 Code, and only in the home thread for that project.

### [`keep-warm`](./keep-warm)

Keeps a T3 Code thread's prompt cache warm while I'm away by scheduling a short keepalive ping into that thread. Pings never use tools. A separate check runs every four hours, keeps going if I sent a message since the last check, and otherwise stops everything, so keep-warm ends four to eight hours after I go quiet. If I ask for a hard stop ("until 6pm", "for exactly two hours"), it ends at that time no matter what.

- Codex invocation, `$keep-warm`
- Claude Code invocation, `/keep-warm`
- Automatic invocation, ask the agent to keep this thread warm, stop keeping it warm, or show its keepalive status

It runs only inside T3 Code, because it uses T3's scheduled tasks. The ping interval comes from measured cache lifetimes: 50 minutes when Claude Code is writing the 1-hour cache, and 25 minutes for Codex on GPT-5.5 or later. T3 has to stay running and the machine awake.

### [`slop-check`](./slop-check)

Runs my four-question check on a finished change before its commit message is proposed: does it add unnecessary, extraneous, or duplicative code, tests, or documentation; can we foresee it causing regressions; does it solve the general problem or only the examples that prompted it; and is its documentation a log of what was done instead of a concise summary of the outcome. A checker on the other model family from the author reads only the change and its plan and writes one findings file. The session model then checks each finding against the code, fixes what holds, reruns the tests, and reports one answer per question. A question I add in my request, or earlier in the thread, is asked after the standard four. It is not a code review; correctness bugs are `/code-review`'s job.

- Codex invocation, `$slop-check`
- Claude Code invocation, `/slop-check`
- Automatic invocation, ask for a slop check. `have-opus-do-it` and `have-sol-do-it` also run it before handing back a code change.

The checker is Sol when Opus wrote the code and Opus when Sol did. When the other family is out of reach, as Sol is from plain Claude Code, the skill skips the check and says so, and a calling skill still hands back its work.

### [`t3-condense`](./t3-condense)

Replaces the provider's `/compact` in a T3 Code thread, which loses detail every time it runs. A condense exports the thread's whole history to a plain-text record that `rg` can search, writes a checkpoint of what the next session needs, and starts a fresh provider session in the same thread that reads the checkpoint and carries on. The thread, its history, and its worktree stay where they are, under a **New session** divider.

- T3 Code invocation, `$t3-condense`, optionally followed by things to keep in view, such as `$t3-condense keep the migration order in view`
- Automatic invocation, ask the agent to condense, compact, or reset this thread. It never runs unasked.

It runs in a T3 Code thread on any agent, because the history comes from T3 Code's own store and not from the agent's files.

### [`t3-list-side-chats`](./t3-list-side-chats)

Lists the side chats of one T3 Code thread, and settles them when I ask. A side chat is a thread forked from a main thread and shown in that thread's side panel, while an ordinary fork shows as its own thread. T3 Code's thread listing tools never return side chats, so an agent cannot otherwise find them. It works from the main thread, from one of its side chats, or for another thread I name.

- T3 Code invocation, `$t3-list-side-chats`
- Automatic invocation, ask the agent to list or settle a thread's side chats. Listing can also run unasked, because it only reads. Settling runs only when I ask.

Its limits:

- It is a stopgap until T3 Code's tools can list side chats, as three open feature requests ask: [Settle side chats](https://github.com/pingdotgg/t3code/discussions/42780), [Manage native side chats through MCP](https://github.com/pingdotgg/t3code/discussions/32843), and [Let MCP clients access T3 side chats](https://github.com/pingdotgg/t3code/discussions/45778).
- Its script reads the side chat marker from T3 Code's database, whose layout T3 Code does not document, so an update can break it.
- The script checks the layout it relies on and fails when it changes, and the skill then falls back to T3 Code's tools alone.
- The script cannot notice if T3 Code renames or drops the marker itself, and would then count side chats as ordinary forks.
- The fallback also covers a thread on another linked machine, a machine without Python 3, and a sandbox that blocks reads outside the worktree.
- The fallback cannot tell an archived ordinary fork from an archived side chat.
- In the fallback, a busy thread's transfer list can be too large to read, and the skill then stops and says so.
- The script is written for macOS, Linux, and Windows, but I have not tested it on Windows.

### [`wait-what`](./wait-what)

Stops an agent that has lost me and makes it re-pitch, with a little context, in ASD-STE100 Simplified Technical English, using the project's own vocabulary.

- Codex invocation, `$wait-what`
- Claude Code invocation, `/wait-what`
- Automatic invocation, never. This one is mine to trigger.

Adapted from the `wait-what` skill in [mattpocock/skills](https://github.com/mattpocock/skills). His version sources the ubiquitous language from a `CONTEXT.md` file. Mine sources it from the conversation first, then `docs/` if that directory exists, then the code, so it works in a repo that keeps no `CONTEXT.md`.

## Install

Clone this repository and the companion [`dotfiles`](https://github.com/LunarRed/dotfiles) repository side by side:

```bash
mkdir -p "$HOME/GitHub/LunarRed"
git clone https://github.com/LunarRed/skills.git "$HOME/GitHub/LunarRed/skills"
git clone https://github.com/LunarRed/dotfiles.git "$HOME/GitHub/LunarRed/dotfiles"
```

The symlinks are not made by hand. Each skill has two entries in `dotfiles/mise.toml`, one for `~/.agents/skills/<skill>` and one for `~/.claude/skills/<skill>`, and `mise bootstrap dotfiles apply` creates them. The `sync-agents` script in `dotfiles/bin` pulls both repositories with `git pull --ff-only`, refreshes approved third-party skills, and runs that apply step. It refuses to run while either checkout has uncommitted changes.

```bash
"$HOME/GitHub/LunarRed/dotfiles/bin/sync-agents"
```

Codex discovers a skill through `~/.agents/skills`. Claude Code discovers it through `~/.claude/skills`. Both link to the same files in this repository, so every edit has one source of truth.

Start a new agent session if a newly linked skill does not appear immediately.

## Repository structure

```text
skills/
├── README.md
├── as-me/
│   ├── SKILL.md
│   ├── agents/
│   │   └── openai.yaml
│   └── references/
│       └── messaging-register.md
├── bottom-line/
│   └── SKILL.md
├── have-opus-do-it/
│   └── SKILL.md
├── have-sol-do-it/
│   └── SKILL.md
├── home-thread-setup/
│   ├── SKILL.md
│   └── assets/
│       └── status-page.html
├── home-thread-update/
│   └── SKILL.md
├── keep-warm/
│   ├── SKILL.md
│   └── agents/
│       └── openai.yaml
├── slop-check/
│   └── SKILL.md
├── t3-condense/
│   ├── SKILL.md
│   └── scripts/
│       └── export_record.py
├── t3-list-side-chats/
│   ├── SKILL.md
│   └── scripts/
│       └── list_side_chats.py
├── wait-what/
│   ├── SKILL.md
│   └── agents/
│       └── openai.yaml
└── .gitignore
```

Every skill has a `SKILL.md` entry point with its name, triggering description, and instructions. A skill can also include references, scripts, assets, and agent-specific metadata when they are useful.

## Customize `as-me`

Edit [`as-me/SKILL.md`](./as-me/SKILL.md) to change universal writing rules. Edit [`as-me/references/messaging-register.md`](./as-me/references/messaging-register.md) to preserve personal wording, structure, and register patterns learned from real message edits.

Keep messaging-app formatting out of the register unless it came from a direct instruction or screenshot. Copied messages can lose or transform whitespace, markup, quotes, and inline code.

## Customize `have-opus-do-it` and `have-sol-do-it`

Edit [`have-opus-do-it/SKILL.md`](./have-opus-do-it/SKILL.md) or [`have-sol-do-it/SKILL.md`](./have-sol-do-it/SKILL.md) to change the dispatch rules or how much rework the session model may apply directly during review. The "Choose the worker" section is where each file names its model family and carries that family's quirks. The rest of the two files is meant to stay identical, so a change to the shared workflow goes in both.

Both skills are model-invocable, so I can ask for them in a plain sentence. Their descriptions tell the agent to use them only when I name Opus or Sol and never to infer them from the task, because they spawn paid subagents. Keep that guard in the description if you edit it.

## Customize `home-thread-setup` and `home-thread-update`

Edit [`home-thread-setup/assets/status-page.html`](./home-thread-setup/assets/status-page.html) to change how the status page looks. It is the template setup publishes. Neither skill republishes an existing page, so a template change reaches an existing page only when that page is republished by hand. Edit the "Phase checklist" in [`home-thread-update/SKILL.md`](./home-thread-update/SKILL.md) to change how a thread is sorted into a phase. The same file holds the snapshot shape, which the page template reads, so a field change goes in both files.

## Customize `keep-warm`

Edit [`keep-warm/SKILL.md`](./keep-warm/SKILL.md) to change the default intervals, the window, or the prompts T3 posts into the thread. Every ping and check prompt shows in the thread as a message from me, so keep them short and tool-free where possible.

The Codex interval follows OpenAI's documented 30-minute minimum cache lifetime. OpenAI's Codex lead said in October 2026 that signed-in Codex keeps its cache indefinitely, but local logs still showed gpt-6.1-sol losing it after 41 to 52 idle minutes, so the interval stays until that changes.

Pings that come due during a long turn queue behind it and run back to back afterward. Changing the model, tools, or system prompt, or compacting the thread, invalidates the cache whatever keep-warm does.

## Customize `t3-condense`

Edit [`t3-condense/SKILL.md`](./t3-condense/SKILL.md) to change the checkpoint's headings or the message that starts the fresh session. Edit [`t3-condense/scripts/export_record.py`](./t3-condense/scripts/export_record.py) to change the record format. The script uses only the Python 3 standard library.

Each condense writes two files to `~/.t3-condense/<thread-id>/`, numbered together: `record-001.txt` and `checkpoint-001.md`, then `002`, and so on. They live outside the worktree for three reasons. A thread's history can hold secrets, and a file outside every repository can never be committed. The path is the same in every project, with no ignore rule to set up. And the files survive the removal of a worktree, which a thread can outlive. Nothing cleans this folder up, so delete a thread's folder by hand once the thread is finished.

Each record holds the whole thread up to that point, including what a forked thread inherited from its source thread, so the newest one is the only one a session needs. The script reads T3 Code's database at `~/.t3/userdata/statev2.sqlite`, or under `$T3CODE_HOME` when that is set, and opens it read-only. The record truncates a tool result larger than 20,000 bytes around a marker that states how many bytes were cut.

Known limits:

- The script reads a database layout that T3 Code does not document, so a T3 Code update can break the export. It then fails with an error, and the skill stops without starting a fresh session.
- The record covers this thread. A subagent's own steps live in its own thread, and the record holds only its prompt and the report it returned.
- A fresh session cannot reach the old session's background commands or subagents, so the skill stops when one is still running.
- The skill stops when another message is already queued in the thread, because that message would run in the old session after the checkpoint was written. A queued keep-warm ping stops it too.
- The fresh session's first message shows in the thread as sent by the agent, because the skill sends it.
- An agent whose sandbox blocks reads or writes outside the worktree will fail the export.

### Optional: record before native compaction

The **Compact** chip, idle compaction, auto-compaction, and a typed `/compact` all still use the provider's own compaction. A Claude Code `PreCompact` hook can run the same export first, so those paths leave a record too. It is not installed by default. To opt in, add this to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PreCompact": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$HOME/.claude/skills/t3-condense/scripts/export_record.py\" --hook || exit 1",
            "timeout": 60
          }
        ]
      }
    ]
  }
}
```

In hook mode the script writes the record only, with no checkpoint, and asks the compaction summary to end with the record's path. In a Claude Code session outside T3 Code it does nothing. The command ends in `|| exit 1` because Claude Code blocks compaction on exit status 2, which `python3` returns when it cannot find the script. With it, a failed export never blocks compaction.

## Customize `wait-what`

Edit [`wait-what/SKILL.md`](./wait-what/SKILL.md) to change which ASD-STE100 rules the agent applies, or to change where it looks for the project's vocabulary. The sourcing list is deliberately ordered, so a repo with its own glossary path only needs that one line changed.

Keep `disable-model-invocation: true` in the frontmatter. The skill body is written as something I say, so an agent should never fire it at itself.

## Update

Run `sync-agents` on each machine. On my Mac I run it by hand; on the headless server a systemd timer runs it daily. It pulls `main` of both repositories, so a change reaches a machine only after it is merged and pushed.

Removing a skill needs one manual step. `mise` only creates and repairs the links it is configured for; it never deletes one. After a skill's entries leave `mise.toml`, remove its two stale links by hand on each machine:

```bash
rm "$HOME/.agents/skills/<skill>" "$HOME/.claude/skills/<skill>"
```

## Add another skill

1. Create a new top-level directory named after the skill.
2. Add and validate its `SKILL.md` file.
3. Add supporting references, scripts, assets, or metadata only when the skill needs them.
4. Add the skill to the catalog in this README.
5. Add its two symlink entries to `mise.toml` in the `dotfiles` repository, merge this repository first, then `dotfiles`, and run `sync-agents`.
