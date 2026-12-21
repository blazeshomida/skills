---
name: handoff
description: Compact the current session into a handoff document that another agent or person can continue from without this conversation, led by the Linear issue and the skills revision and linking records instead of copying them. Started by the user, optionally with what the next session will do.
disable-model-invocation: true
metadata:
  adapted-from: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/handoff"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock"
---

# Handoff

Write a handoff so that someone with no access to this conversation can continue the work. When the user says what the next session is for, tailor the document to that and leave out what it will not need.

## Gather

1. Find the tracking record: the Linear project and issue for this work. When there is none, write "untracked" and suggest one; do not create it unasked.
2. Find the skills revision: the Skills commit the consuming repository approves, usually pinned in its AGENTS.md. When none is pinned, give the commit actually read and say it is not pinned.
3. Check the current state rather than recalling it: repository, branch, head commit, pull request and its checks, uncommitted changes. Mark anything carried over from earlier in the session without checking as unverified.

## Document

```md
# Handoff: {objective in a few words}

Written {YYYY-MM-DD HH:MM, time zone}. Every claim below was true then. Check current state (branches, pull requests, issues, checks) before acting on it.

- **Linear:** {project}, {issue identifier and link}, or "untracked"
- **Skills revision:** {commit} ({pinned by the consumer | read, not pinned})

## Objective and scope
## Repository, branch, pull request and verified revision
## Current baseline
## Completed work and evidence
## Decisions and requirements
## Validation results and limitations
## Open questions, blockers and risks
## Next action and acceptance criteria
## Suggested skills
```

- Link instead of copying. Point to issues, pull requests, commits, specs, ADRs, glossaries and Notion pages by URL or path, and summarize only what no record holds.
- Label each piece of evidence by kind: ran locally, ran in CI, reported by another assistant, verified only with mocks, or not run.
- Separate accepted decisions from proposals, and keep negative results and abandoned approaches with the reason they were dropped.
- Name one next action with acceptance criteria someone else can check.
- Under suggested skills, name the skills from this collection the next session should load, each with a one-line reason, at the revision above.
- Redact credentials, tokens, sign-in links and codes, and personal information.

## Delivery

Give the document in the conversation. Posting it as a Linear comment or saving it anywhere outside the session is a write: ask first, and post only where the user approves. When the user wants a file, save it to the operating system's temporary directory (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows) unless they name a path, not inside the repository.

Source: adapted from Matt Pocock's [handoff skill](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/handoff/SKILL.md) (MIT, commit 6634aff, accessed December 21, 2026; [upstream license](LICENSE-mattpocock-skills.txt)). Changes: a fixed field list led by the Linear issue and the skills revision; evidence labels; verified versus carried-over state; delivery in the conversation, with any outside post approved first. Kept: the timestamp with its check-before-acting warning, links instead of copies, suggested skills and redaction.
