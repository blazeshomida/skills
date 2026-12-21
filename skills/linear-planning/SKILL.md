---
name: linear-planning
description: Turn a settled plan or conversation into a spec, Linear tickets with native blocking relations, or both, after the user reviews the breakdown.
disable-model-invocation: true
metadata:
  adapted-from-spec: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-spec"
  adapted-from-tickets: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-tickets"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock"
---

# Linear planning

Turn work the user has already settled into a spec, a set of Linear tickets, or a spec followed by its tickets. This skill synthesizes; it does not interview. When the plan still has open branches, say which and suggest settling them first with the grilling skill, or carry them as open questions.

## Choose the output

Ask for the output only when the request leaves it unclear:

- **Spec only**: follow [the spec reference](references/spec.md).
- **Tickets only**, from an existing spec, issue, document or plan: follow [the tickets reference](references/tickets.md).
- **Both**: write the spec, get it approved, then break it into tickets that link back to it.

## Gather context

1. Read the source in full: the conversation, and any issue, document or spec the user names, with its comments.
2. Inspect the repository where the work lands. Use the vocabulary in its `GLOSSARY.md` and respect the decisions in `docs/adr/`, following the software-design skill's domain model reference when a project keeps them elsewhere.
3. Resolve the Linear destination: the workspace, team and project named by the user or by local instructions such as AGENTS.md. Ask when none names one; a guessed team is hard to tidy up.
4. Search that team and project for existing issues and documents covering the same work. Extend, link or reuse them instead of filing duplicates, and show the user any overlap.

## Authorization

Creating or changing Linear records is an outside write. Show the user the full draft first: the spec text, or the ticket breakdown with titles, blockers and acceptance criteria. Their approval covers the records they saw. Leave existing parent issues, projects and their statuses unchanged unless they ask.

## Completion

Done when every approved record exists, its relations and links read back correctly, and the user has a list of the created or updated identifiers with links. Report anything skipped, failed or left as an open question. Planning does not authorize implementation.

Source: adapted from Matt Pocock's [to-spec](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-spec/SKILL.md) and [to-tickets](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-tickets/SKILL.md) skills (MIT, commit 6634aff, accessed December 21, 2026; [upstream license](LICENSE-mattpocock-skills.txt)). Changes: one hand-started skill for Linear; native blocking relations, checkbox acceptance criteria and an Agent notes section; duplicate search; review before any record is created; his triage labels and setup step removed.
