---
name: grill-with-docs
description: Run a grilling session that records each settled domain term in the repository glossary and each hard-to-reverse decision as a decision record as it settles, with research-level decisions filed to Notion on approval. Started by the user.
disable-model-invocation: true
metadata:
  adapted-from: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/grill-with-docs"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock"
---

# Grill with docs

Grilling plus recording. Run the grilling skill's rounds unchanged; this skill decides where each settled answer is written and when.

## Before the first round

1. Load the grilling skill and the software-design skill's domain model reference (`software-design/references/domain-model.md` in this collection). Where the host cannot load them by name, read both files from the collection directly. If either is unavailable, say so and stop rather than improvising the formats.
2. Find the existing records: a root `GLOSSARY.md` or `GLOSSARY-MAP.md`, `docs/adr/`, or the convention the project's AGENTS.md names instead. Read them before the first round. They are settled vocabulary and decisions; a plan that contradicts one puts that record back on the frontier as a question.
3. Find where research-level decisions live, such as a Notion research or decision page named by the user or by AGENTS.md. If nothing names one, ask in the first round instead of guessing a page.

## Where each settled answer goes

| What settled | Where it goes | When |
| --- | --- | --- |
| A domain term, or its _Avoid_ alternatives | The context's `GLOSSARY.md` | The turn it settles |
| A repository decision that passes the domain model reference's three tests | A new numbered record in `docs/adr/` | The turn it settles |
| A research-level decision, such as a hypothesis, method, dataset choice or product bet that is not about this repository's structure | Notion, linked from the record when it bears on the repository | After the user approves the text |
| A decision that replaces an earlier one | A new record; the old record stays, marked superseded and linked to the new one | With the new record |
| Anything else: preferences, ordering, small reversible choices | The session's decision list only | At completion |

Create `GLOSSARY.md` and `docs/adr/` only when the first term or decision settles. Record only what the user decided. A recommendation they have not accepted, or an answer labeled inferred or assumed, stays an open question, not a record.

## Writes and authorization

- Repository records are local edits. Make them in the working tree on a branch and show the diff at the end of each round. Commit, push or open a pull request only through the repository's normal process and when the user asks.
- Notion is an outside write. Show the destination page and the full text, and create or change the page only after the user approves it. When the user prefers, keep the research decisions as a list and file them together at completion.
- Do not rewrite or delete an existing record to fit a new answer; replace it as the table says.

## Completion

Follow the grilling skill's completion, then list every record created or changed with its path or link, any research decisions still waiting to be filed, and the items deliberately deferred. Recording the decisions does not authorize building them.

Source: adapted from Matt Pocock's [grill-with-docs skill](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/grill-with-docs/SKILL.md) (MIT, commit 6634aff, accessed December 21, 2026; [upstream license](LICENSE-mattpocock-skills.txt)). Changes: his two-line wrapper is expanded to say where each answer goes and when; research-level decisions go to Notion after approval; superseded records are kept and linked instead of deleted; existing project conventions take precedence.
