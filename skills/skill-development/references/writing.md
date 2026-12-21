# Writing for agents

Use these rules for any text an agent reads: a skill's description and body, a reference, an `AGENTS.md` or `CLAUDE.md` line, a doc reached through a link. The aim is a predictable **process**: the agent takes the same path through the document on every run, even when its output differs.

## Context pointers

A **context pointer** is text that stays in the agent's context, names material outside it and states when to read that material. A skill's description is one; a line in `AGENTS.md` that links a doc is another; so is a link in `SKILL.md` to a reference. The wording of the pointer, not the quality of its target, decides whether the agent reaches the material. When essential material goes unread, sharpen the pointer first and inline the material only if that fails.

A pointer does two jobs: say what the material is, and list the **branches** that should send the agent to it. A branch is a distinct case the document handles.

- Put the word that triggers the pointer first.
- Give each branch one trigger. Synonyms for one case count as one branch.
- Leave out what the target already says about itself.

Write a link inside a skill as a condition and a destination: `For a breaking change, read [migration guidance](references/migrations.md).` The condition is what makes the agent read it at the right moment and skip it otherwise.

## The two loads

Every line spends one of two budgets.

- **Context load** is always-loaded text: descriptions, `AGENTS.md`, `SKILL.md` once the skill is active. It costs tokens and attention on every turn it is present, whether or not it applies.
- **Attention load** is the human's: knowing which documents and user-invoked skills exist and when to reach for each. Spend it where human judgement belongs, such as deliberately starting a workflow with side effects.

Material behind a pointer costs only the pointer's line until it is read. Material with no pointer costs no context but depends entirely on someone remembering it.

## Placement

A document holds **steps**, the ordered actions the agent performs, and **reference**, the rules and facts it consults. Place each piece by how soon every run needs it:

1. Steps in `SKILL.md`.
2. Reference in `SKILL.md` that most runs consult.
3. Reference in a separate file behind a pointer, for material only some branches reach.

Inline what every branch needs and disclose what only some branches need. Keep a concept's definition, rules and caveats together under one heading, so that reading one part brings the rest. A long document thins attention even when every line is accurate; split it by branch or move reference down a level before adding more.

## Completion criteria

End every step on a **completion criterion**: the condition that tells the agent the step is done.

- **Checkable**: the agent can tell done from not done. "The failing test now passes" is checkable; "the problem is understood" invites stopping early, because the visible steps ahead pull attention toward finishing.
- **Exhaustive**: the criterion sets the amount of work. "Every changed public export has a test" drives the digging that "add tests" leaves optional. The same works for flat reference: "every rule applied" binds a review checklist.

Sharpen a vague criterion before restructuring. Hide later steps by splitting a sequence only when the criterion stays fuzzy and agents demonstrably rush it, and only across a real context boundary, such as a hand-off or a sub-agent.

## Leading words

A **leading word** is a compact concept the model already knows, used as a token the agent thinks with: *tight* for a fast, deterministic loop; *red* for a test that fails on the bug; *frontier* for the decisions that can be made now. Each repetition reinforces one region of behavior for a few tokens. Prefer an existing word to a coined one, which recruits no prior knowledge and must be defined. Look for a phrase or list repeated at several sites, or a sentence spent gesturing at one idea, and replace it with the word. When the same word appears in prompts, docs and code, pointers that use it fire more reliably too.

## Positive instructions

State the behavior you want. A prohibition puts the unwanted behavior into context and can make it more likely: "write one-line comments" works better than "don't write long comments". Keep a prohibition only for a hard guardrail that has no positive form, and pair it with the target behavior.

## Pruning

- **Single source of truth**: give each meaning one authoritative home and link to it from elsewhere. Duplicates drift and inflate a rule's apparent importance.
- **The environment is a source**: configuration, scripts, directory layout and `--help` output already answer one-command lookups. Write down what the agent cannot find by looking: the unwritten convention, the reason for a choice, the trap no file reveals.
- **No-ops**: test each sentence by whether it changes behavior from the model's default. When it does not, delete the whole sentence rather than trimming words. A word too weak to move the default is also a no-op; replace it with a stronger word. Settle disagreements about the default with [evaluation](evaluation.md), not debate.
- **Sediment**: remove lines that no longer bear on the task, because the behavior or the world they describe has changed. Adding feels safe and removing feels risky, so stale layers accumulate unless each revision checks them.

## Revision pass

When revising agent-facing text, finish only when every sentence has been tested:

1. Check each pointer against the pointer rules above.
2. Give every step a checkable completion criterion.
3. Replace restated phrases with leading words and rewrite prohibitions as targets.
4. Delete no-ops, duplicates, environment caches and sediment.
5. Report before and after word counts, and mark behavioral evaluation as pending unless it ran.

Source: adapted from Matt Pocock's [writing-for-agents skill](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/writing-for-agents) (`SKILL.md`; MIT, commit 6634aff, accessed December 21, 2026; [upstream license](LICENSE-mattpocock-skills.txt)). Changes: condensed into one reference; examples rewritten for this collection; "cognitive load" renamed attention load; invocation guidance from `SKILL-MECHANICS.md` left to this skill's workflow; no-op disputes route to the evaluation guidance; a revision checklist added.
