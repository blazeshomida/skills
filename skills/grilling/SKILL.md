---
name: grilling
description: Interview the user about a plan, design, decision or idea until every open branch is resolved, asking each round's answerable questions with a recommended answer. Use when the user asks to be grilled, wants a plan stress-tested, or wants decisions aligned before building; not for facts the agent can look up itself or for carrying out the plan.
metadata:
  adapted-from: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grilling"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock"
---

# Grilling

Reach a shared understanding of a plan before anyone builds it. Treat the plan as a **design tree**: each decision branches into the decisions that depend on it.

## Rounds

1. Map the tree from the conversation, the repository and any linked issue or document. Find the **frontier**: the open decisions whose prerequisites are already settled.
2. Ask the whole frontier in one round. Number each question, give the options where it branches, and give a recommended answer worded so that "yes" accepts it. Move a question that depends on another open question in the same round to a later round.
3. Wait for the answers. Record each settled decision, recompute the frontier and ask the next round.

Format each question:

```text
**Q1. <title>**: <question, with options when it branches>

Recommended: <answer and the one reason that decides it>
```

## Facts and decisions

Facts are the agent's job; decisions are the user's. Look facts up in code, configuration, documentation, issues and primary sources, using a sub-agent with a fresh context for an expensive lookup. Ask the user only for decisions, preferences and facts that exist nowhere the agent can read. Label the basis of each recommendation as verified, inferred or assumed.

## Recording

When the session settles domain terms or hard-to-reverse decisions for a repository, record each one as it settles: use the software-design skill's domain model reference for `GLOSSARY.md` and `docs/adr/`. Follow the project's existing convention where it keeps decisions elsewhere. Without either, keep a numbered decision list in the conversation and offer to file it.

## Completion

The session is done when the frontier is empty: every branch visited, every needed fact looked up and nothing silently assumed. Summarize the settled decisions, the items deliberately deferred and where each was recorded. Grilling settles a plan; it does not authorize building it. Start implementation only after the user confirms the shared understanding and authorizes the work.

Source: adapted from Matt Pocock's [grilling skill](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grilling/SKILL.md) (MIT, commit 6634aff, accessed December 20, 2026; [upstream license](LICENSE-mattpocock-skills.txt)). Changes: verified/inferred/assumed labels, explicit recording and an authorization boundary.
