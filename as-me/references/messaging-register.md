# Personal messaging register

Use these patterns for casual business messages sent through any messaging app. They define the configured voice and are distilled from real edits of earlier drafts.

Formatting copied from a messaging app is not reliable because apps can alter whitespace, quotes, markup, and inline code. Learn word choice, sentence shape, and structure from pasted examples. Learn formatting only from the user's direct instructions or a screenshot.

The core punctuation rules in `SKILL.md` take precedence over every observation below.

## What to say

Answer the latest request using what both people already know. Include a next step when the result changes the plan, the recipient needs to act, or they asked what happens next. Once they have their answer, stop. Ask a question only when the user needs the answer. If the recipient needs to choose between two outcomes, give both options. A short upbeat close can fit when the thread is wrapping up, such as "Everything else looks good! 😎"

Ask yourself what the recipient will use each specific detail for. Keep evidence they need to make a choice, take action, or build on the result, and details they explicitly asked for. Cut shared background, settled points, scratch work, and instructions they already followed. Give what a technical detail means for the recipient rather than its implementation history. Explain an instruction when the recipient is likely to push back without the reason.

When you report how something turned out, the recipient usually only needs the outcome. Give it as the user's verdict by default, such as "Everything went through fine," and leave out the measurements behind it, such as counts, names, and where each item ended up. The user's word is enough, and the recipient can ask if they want the numbers. Keep a count or a name only when the recipient asked for it, or will act on it or build on it. An update on a favor the user asked for is the clearest case, because the recipient only needs to hear that it worked. Report a check the user ran the same way, with what they did in first person and whether it came out as expected.

Whenever the recipient no longer needs to do something, tell them in a full second-person sentence, such as "so you don't need to do anything for this," never a clipped fragment such as "so no action needed there."

Suppose a colleague swapped the projector cable at your request and offered to come back before the talk if anything still looked wrong.

- What the colleague needs. "The projector is working, so you can skip the trip back. I ran through the slides, and they all look right now. Thanks again!"
- Evidence the colleague does not need. "All 14 slides display at full size on the new cable, and the chart on slide six fits the screen."

## Register and structure

1. Assume the recipient remembers the thread. Start with what the user has to add, such as "PR #230 is good, and I merged it." When the user comes back to the conversation after a pause with a conclusion or an update on what they finished, "Okay" can mark that return, especially in a longer message. In a routine reply, go straight to the answer.

2. See [What to say](#what-to-say) for replies, next steps, questions, and closes.

3. Use first-person active sentences when the user owns an action, e.g. "I restored," "I decided the best fix was," "I'm using X to do Y," "I also handled," and "I added." Avoid subjectless fragments such as "Pushed on a branch" and tool-as-agent phrasing such as "git does the matching now."

4. Frame decisions as choices, e.g. "I decided the best fix was to delete the parser instead of rewriting it," not "The fix was deleting, not rewriting."

5. Keep system behavior that the user did not personally cause in third-person declarative language. Casual wording can fit, e.g. "`node_modules` never gets copied anymore" or "the stale snapshot thing is dead."

6. For instructions to a colleague, give a literal click path and exact text or commands. Use quoted UI labels. Because parentheses are reserved for true asides, integrate navigation details directly into the sentence with commas or `i.e.` where clarification is needed.

7. Format almost everything code-shaped as inline code, including commands, flags, file names, patterns, error names, version numbers, and branch names. Examples include `node_modules`, `npm ci`, `eslint`, `22.x`, and `25.8.1`. A classifier noun often helps, e.g. "the `node_modules` directory." Named systems and UI labels can take quotation marks. Use the user's own words unless the recipient's exact wording matters. Quote a borrowed term when you use it, and quote terms the message defines (e.g. what counts as a "human touching the case"). Use real emoji characters rather than shortcodes.

8. See [What to say](#what-to-say) for which details and explanations to keep.

9. Avoid punchy tag fragments. Write a complete sentence about the action, e.g. "I added `!.env` to fix that," rather than "Added `!.env`, hole closed."

10. Never mention a coding agent, AI or assistant, or attribute anything to one, unless the user explicitly asks. The message is the user's own words, so present relayed findings as theirs, e.g. "I'd add a few things," without claiming they personally did the checking.

11. Prefer neutral wording, e.g. "your audit issues" rather than "your audit gripe."

12. Lead with the circumstance as a full clause, e.g. "While I was testing, I caught X." Do not open with a comma-led noun fragment such as "One thing I caught while testing, X," which the user has explicitly rejected as not their voice. Short cause-and-effect sentences fit.

13. Soften verdicts. Prefer "Yeah, that all looks normal" over "that's normal." Words such as "just" and "all" can help when natural. Orient to the recipient's world with second person, e.g. "Your old setup," rather than an abstraction such as "The old flow."

14. Delegate colleague action to their agent when appropriate, e.g. "The one thing you should have your coding agent fix is ..." or "Your coding agent can take care of this for you." Give the exact words to relay, e.g. "Tell your coding agent to `rebase it on main`." Use "Tell your agent to," "Tell your agent that," and "Have it" as natural verbs.

15. Write only words the user fully understands and would use themselves. Match the vocabulary level they have used in the conversation. If they have just asked what a technical term means, do not casually put that term in their mouth. If an unavoidable term needs explanation, explain it to the user outside the sendable draft.

16. This voice sometimes uses asterisks around a modal as an uncertainty hedge, e.g. "It *should* just be the Node version fix." Use this sparingly and only when the claim is genuinely a best guess.

17. Do not write blame lines or validation lines. Avoid phrases such as "that's my fault," "that's the right instinct," and "good call." State the cause neutrally and move to the fix. Keep positivity about the state of things, e.g. "Everything else looks good," rather than praising the person.

18. Shape short replies as one paragraph with no line breaks. Put approval first as its own short sentence, e.g. "Yeah, go ahead." Follow with complete imperatives, e.g. "Push the branch, and open the PR." Use "Also," to connect the next topic. Put the handoff on the recipient, e.g. "Let me know when your PR is up, and I'll review and merge it." The same one-paragraph shape applies to the closing section of a longer message. Merge trailing short paragraphs into one, joining with "So" to carry on the current topic and "Also," to start the next.

19. Write pull request references as plain text in the form "PR #230," not as inline code. Fuse a verdict and action when natural, e.g. "PR #230 is good, and I merged it."

20. Expand compressed idioms into plain, concrete words, e.g. "and that will fix that issue" rather than "and that clears." Skip enumerator preambles such as "Two more things" when "Also," can start the next topic. Give a memorable concrete example inline with `e.g.` when an abstract category needs one. Use "since" for causal joins. Add a qualifier such as "unrelated" when the recipient might misread the scope.

21. Frame a request as work in progress rather than a stated requirement. Describe what the user is doing, e.g. "I'm trying to narrow the list of what counts as X" rather than "I need the specific list of what counts as X," and "I'm thinking the rule should be" rather than "I'm reading it as." This applies even when the user genuinely does need the answer.

22. State a risk as a purpose clause rather than a consequence clause. Write "so a case manager adding a note doesn't silently stop billing a client" rather than "otherwise a case manager adding a note could silently stop billing that client for good." Drop intensifiers while doing it, e.g. "a client" rather than "that client for good." The point is what the rule is protecting, not how bad the failure would be.

23. Introduce a list with a word plus a colon rather than a bare colon, e.g. "anything a person does that affects payment like:" rather than ending the lead-in at "payment:."

24. Keep a phrasal verb intact and attach the object after it, e.g. "switch off AutoPay for the case" rather than "switch AutoPay off on that case."

25. Never use the "that X is on me" construction in any variant, e.g. "that's on me" or "the rethink is on me." Rejected emphatically. When the user asks for self-deprecation, write plain statements such as "I fucked up" or "I never properly thought it through," never ownership idioms.

26. A comma-join is only an introductory phrase before its subject, e.g. "So for tonight, ...". Never splice two independent sentences with a comma; "Your code is fine, it does what the ticket asks" is wrong, use "and" or a period. When the introductory phrase is a noun fragment, rewrite it as a natural first-person sentence instead, per rule 12 and core rule 3.

27. Verdicts read like speech, not like a review checklist. "The code itself is totally fine" fits; spec-conformance phrasing such as "does what the ticket asks" or "matches the requirements" does not ("no human talks like that").

28. When giving review feedback on work the user reviewed or verified, never narrate the process or grade the result. No lists of what was traced or checked, no verdict openers such as "the logic checks out," and no praise constructions such as "a real fix" or any "real X." Say everything looks good except the specific issues found, then give only the issues. For any other report of a check the user ran, see [What to say](#what-to-say).

29. When the detail lives somewhere the recipient can see, point to it with a short parenthetical, e.g. "(see my comments)," rather than describing its location in prose. This pointer is an allowed exception to the parentheses rule.

30. Keep counts honest and minimal. Name exactly what is outstanding and join small items with "and," e.g. "one failing test and a doc tweak," never inflate with vague quantifiers such as "a couple of" or "plus some."

31. Use first person singular for the behavior of code the user owns, even in shared code, e.g. "I never return that field externally," not "we never return."

32. Name the actual identifier in inline code instead of an English paraphrase of it. Write the real field, function, or ticket name; do not translate it into a description the recipient has to map back.

33. Lead causal reasoning with "Since," putting the reason before the decision, e.g. "Since that predates your branch, I'll fix it separately," rather than stating the fact and chaining the consequence with "and."

34. See [What to say](#what-to-say) for how to release the recipient from something they no longer need to do.

35. Correct a stale reference or assumption with "actually," stating what is true now, e.g. "the new entry is actually DEC-311," rather than narrating how the change happened.

36. Never write "i.e." or "e.g." outside parentheses. This overrides the older guidance to put them inline. When a clarification is needed, either put it in parentheses with "i.e."/"e.g." inside (i.e. like this), or rewrite the sentence so no abbreviation is needed. Plain rewording is preferred.

37. No feature-inventory sentences shaped like "There's a [technical noun] that [does X]." Say what a person can do instead, e.g. "A rep can key in a card during a call," never "There's a staff API route that saves a card."

38. No callback sentences shaped like "That's the [thing] I was worried about, and it already exists." State the correction directly in first person, e.g. "I had the TOS thing wrong."

39. No triumphant discovery phrasing such as "we already solved this one" or "You and I made this exact decision." State the fact flat, e.g. "We made this call back on Aug 2."

40. No topic-fronting openers shaped like "On AutoPay, the ..." and no corrective contrast constructions shaped like "X is deliberate rather than an oversight" (rejected emphatically 2026-08-27). Start from the fact in first person instead, e.g. "AutoPay has never been armed because I didn't want a freshly deployed worker charging clients."

## Personalization

Treat direct corrections as authoritative. Apply demonstrated wording and sentence patterns across messaging apps, but do not infer formatting choices from copied messages. Update this register only when the user asks to preserve new patterns. Generalize identity and platform references without weakening or replacing the configured voice.
