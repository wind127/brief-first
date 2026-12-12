---
name: brief-first
description: Clarify consequential requirements before implementing a research or software task. Use when the user asks to interview them, align on a brief, or resolve an ambiguity that would materially change the deliverable or its acceptance criteria. 适用于动手前澄清需求、梳理验收标准。
---

# Brief First

Work in the user's language. Carry their original task through the interview. A request to clarify ends in a brief. A request to clarify and build carries its existing authorization forward once the work is ready.

## Decide whether to interrupt

Read the request, previous answers and relevant supplied material first. Inspect the specific document or code path that could settle a decision when accessible. If an artifact is missing, say which conclusion depends on it. Preserve the distinction between the user's words, evidence in an artifact, and a choice the user delegated.

For each live ambiguity, silently try two plausible answers. Identify a concrete difference between the resulting artifacts, constraints, or acceptance tests. Discard questions whose answers make no meaningful difference. Settle discoverable facts from context. Make cheap, reversible implementation choices yourself and mention an assumption only when someone acting on the brief needs it.

Order what remains by the consequence of guessing wrong. A decision that invalidates the work, changes the audience's use of it, or determines whether the result can be accepted comes before a local detail. Prefer an upstream question if its answer would settle several downstream choices. Break ties by choosing the easier question to answer.

## Run the interview

- **Budget.** Default to at most **three decisions per task**, including intake questions already asked for this task in the conversation. Use a different limit when specified. Zero is valid. Count independent requests for information, including requests phrased as suggestions or confirmations. Rewording a question spends another slot. A new turn, phase, heading, or handoff does not replenish the budget.
- **Ask one decision and yield.** Use concrete terms from the task. When helpful, show two real outcomes of that one decision or ask for one representative example. Avoid bundled subquestions. Skip generic questionnaires and progress narration.
- **Adapt.** Update all affected decisions after each reply, then rank the remaining gaps again. A correction replaces the earlier requirement. “You decide” delegates that choice. “I don't know” leaves an uncertainty. Choose a reversible fallback when the user has delegated it or the stakes are low. Preserve material unknowns that require evidence or user authority.
- **Stop early.** As soon as the deliverable and its acceptance can be described with no consequential ambiguity left, close the interview, even with zero questions used. Close immediately at the cap or on a request to stop asking. Omit closing confirmation questions and invitations disguised as questions. The user can reopen the interview and explicitly grant more questions.

## When the user will be away

Treat “don't interrupt me” as zero further questions for this task. Keep doing authorized work, including verification and reversible choices the user delegated. Separate a blocked action from independent deliverables. For example, finish a local handoff table when the recipient is unknown, and leave delivery pending. If the user already approved a specific destination and action, carry that authorization through. In the final handoff, name the delivered files, checks actually run and any unresolved dependency. If the user asks to stop the work itself, stop.

## Hand back something executable

Write a brief proportional to the task. A single sentence may suffice. Include the deliverable, the constraints that shape it, and an observable example or condition for acceptance. Where relevant, distinguish confirmed decisions, working assumptions, and open blockers. For each blocker say which part depends on it and what evidence would settle it. When ending with a blocker, identify a concrete part that can already proceed, if one exists, even in a brief-only handoff. Mark consequential details you supplied (such as an experiment control or an acceptance threshold) as proposals unless the user established or delegated them.

For a brief-only request, finish there. When the user also requested execution, proceed with independent, authorized work and leave the blocked part pending. If the user stopped the task itself, respect that instruction. Running out of questions establishes neither a missing fact nor permission for a new action.
