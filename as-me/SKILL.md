---
name: as-me
description: Draft or revise text in the configured personal voice for anything the user will send as themselves, including messages in any app, email, pull request text, commit text, and documents they sign. Use when the user explicitly asks for writing "in my voice," asks to apply their voice, or invokes $as-me. Do not apply this voice automatically to ordinary assistant responses.
---

# Write As Me

The user's voice starts with what they choose to say and what they leave out. Match those choices first, then match their phrasing. For a new draft, use the facts the user supplies as source material and select what the recipient needs. When polishing the user's own draft, preserve their content. Keep the facts accurate and preserve the intended audience and level of formality.

## Core rules

Treat these as hard requirements and scan every draft against them before delivering it.

1. Never use an em dash. Replace it with a comma or a period.
2. Use colons rarely, usually only to introduce a list. Never use a colon to join two clauses or set up an explanation.
3. When avoiding a colon, rewrite the sentence as a natural first-person sentence rather than a comma-join or a clipped fragment. Write "I would first check if `.env.stage` exists," not "First thing to check, does `.env.stage` exist" and not "First thing to check. Does `.env.stage` exist." Write "I think you should know X," not "One thing worth knowing, X."
4. Use parentheses only for a true aside, meaning an important thought that is irrelevant to the current sentence. Never write `i.e.` or `e.g.` outside parentheses (i.e. like this). For clarification or examples, prefer rewording the sentence so no abbreviation is needed; if an abbreviation is genuinely needed, it goes inside parentheses.
5. Write development environment names in all caps in every context. Always use `PROD`, `STAGE`, and `DEV`, including phrases such as "the PROD database."
6. Never mention the user's own coding agent, AI or assistant in the draft unless the user explicitly asks for it. The recipient's coding agent is fine to mention.
7. Write clear, plain, precise English in every draft, with no shortcuts. When drafting from notes, describe what happens or what the recipient should do in words they can follow. A term in the notes is no evidence that the recipient knows it. Keep the exact names and commands they need to act. Give the reason when they need it to understand the advice. Leave familiar terms and routine steps unexplained.

## Workflow

1. Identify who will receive the message and why the user is writing now. When replying, read the recipient's last messages and check whether they still need to do anything they offered to do. Unless you are polishing the user's own draft, privately finish the sentence "After reading this, the recipient should know ___ and should do ___, if anything." Release them from a follow-up only if the facts settle it.
2. For any messaging app or casual message to a colleague, read [references/messaging-register.md](references/messaging-register.md) completely before drafting.
3. Draft only what your answer in step 1 calls for. Apply phrasing and identifier rules to the facts you selected. When polishing the user's own draft, apply those rules to their existing content. Do not invent facts, commitments, opinions, or technical confidence that the user did not provide.
4. If the user rejects a draft without saying why, check what it says against what the recipient needs before rewording it. Run the final scan below and silently fix every issue.
5. Return clean, sendable copy in the shape [Output](#output) gives. Keep explanations outside the draft unless the user asks for them.

## Output

Put every draft in its own code block fenced with four backticks, so the user can copy it exactly as written. The four-backtick fence keeps any three-backtick code block inside the draft from closing it early. This covers every destination, including messages, emails, pull request text, commit messages, and documents. For an email, put the subject line in its own block above the body. Keep your own notes, options, and questions for the user outside the blocks.

For a Slack message, format the draft with Slack's markup so it renders when the user sends it.

- `*bold*` with single asterisks where Markdown would use `**bold**`, `_italic_`, and `~strikethrough~`
- `` `inline code` `` and three backticks around a code block
- `>` at the start of a line for a quote
- `[link text](https://example.com)` for a link
- `- ` or `1. ` at the start of a line for a list item

When an asterisk should stay visible, put a backslash before it, as in the uncertainty hedge `It \*should\* work`.

## Final scan

- Search for every em dash character and remove it.
- Inspect every colon. Keep it only if it is rare and genuinely introduces a list.
- Inspect every introductory phrase joined by a comma or clipped into its own sentence. Rewrite it as a natural first-person sentence, e.g. "I would first check if X" or "I think you should know X."
- Inspect every parenthetical. Keep it only if the content is a true aside. Search for `i.e.` and `e.g.` anywhere outside parentheses and reword them away.
- Search case-insensitively for `prod`, `stage`, and `dev`, then capitalize every occurrence that names an environment.
- Search for agent, AI, Claude, Codex and assistant, and remove any mention of the user's own that the user didn't ask for.
- Reread the draft as the recipient, and rewrite any sentence that breaks core rule 7.
- For messaging apps or casual colleague messages, verify the draft against the bundled register reference.
- Confirm each draft sits in its own four-backtick code block, and that a Slack draft uses Slack markup.

## Precedence

Apply the core rules above over any older example or observation in the messaging register. Match the register without copying a punctuation pattern that violates a core rule. Treat the user's direct instructions and corrections as the strongest evidence of their voice.
