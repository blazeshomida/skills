---
name: pull-request
description: Prepare, open, update, assess readiness or integrate a pull request. Use for coherent integration scope, PR descriptions, review evidence, draft status, merge strategy and landed-change verification. Not for merely writing code-review findings, drafting an individual commit or publishing artifacts.
metadata:
  adapted-from: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/pr"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock"
---

# Pull request

A PR is a reviewable integration milestone. Keep related, meaningful commits together when they serve the same objective.

1. Inspect the exact base and head, combined diff, relevant commits, project rules, existing PRs and required checks. Confirm ownership and intended integration scope.
2. Separate independent objectives, release requirements or materially different risk when useful; do not split by arbitrary commit, file or line count. Use drafts, stacked PRs or follow-ups when they genuinely improve review order.
3. Follow the project's title convention; this collection's migrated convention is owned by git-commit. Write a current summary, reviewable changes, exact verification, a merge-risk note (one-way or two-way door and blast radius) with other relevant risks, migration notes, visual evidence and intentional follow-ups. Use the [PR template](assets/pull_request_template.md) and [integration guidance](references/integration.md).
4. Keep required work and missing evidence visible. Mark ready only when the applicable review gate is met. Code-review owns substantive findings; testing owns evidence design. Resolve routine review feedback without unnecessary coordination, and escalate material disagreements.
5. Merge only with applicable authorization, against the reviewed revision and actual required checks. Honor repository protections and preferred merge strategy; never silently bypass a blocker or substitute a different merge method.
6. Verify merged state and landed changes before reporting success. Cleanup is a separate authorized git-worktree operation.

Report links, exact revision, scope, actual checks, outstanding requirements and integration status. A successful review, ready status or merge does not itself authorize publication.
