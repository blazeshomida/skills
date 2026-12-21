---
name: skill-picker
description: Recommend one or two skills from this collection for the work the user describes, with a reason for each, using the reach-for-it-when guide. Started by the user; loads no skill unasked.
disable-model-invocation: true
---

# Skill picker

Match what the user is doing to the fewest skills that would change the outcome. Recommend them; do not run them.

1. Take the work from the user's request or the current conversation, in a sentence or two. If neither says what they are doing, ask once and wait.
2. Read [the guide](references/guide.md). Pick by the moment in the work (planning, building, reviewing, shipping, design), not by matching keywords. When two candidates are close and `skills/<name>/SKILL.md` is readable, compare their descriptions and use the boundaries they state.
3. Recommend one skill, or two when the work clearly spans two moments. Name more only to follow a pairing the guide lists, as an order. Give each a one-sentence reason tied to the user's work, and say which to start with.
4. When nothing fits, say so plainly: routine edits, quick lookups and one-line fixes need no skill.
5. Load and apply none of them. Offer to start the first one. A user-invoked skill starts only by name in Claude Code (`/<name>`); other hosts read its `SKILL.md` directly.
6. If the collection on disk has a skill the guide leaves out, or the guide names one that is missing, mention the drift in one line.

The project's AGENTS.md and the user's explicit choices take precedence over a recommendation.

## Reply shape

```text
Start with debugging: the import drops rows without an error, so find where the first row goes missing.
Then testing: pin that cause with a regression test before you fix it.
Want me to start with debugging?
```
