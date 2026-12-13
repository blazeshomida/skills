---
name: git-commit
description: Draft, validate or create commit messages and commits; use for meaningful commit boundaries, scoped tags, Gitmoji, stable and unstable change classification, staging and commit-history conventions. Not for PR merging, worktree cleanup or publishing a release.
---

# Git commit

A commit is an understandable unit of change, not a unit of PR overhead.

1. Inspect repository instructions, branch, staged and unstaged diff, relevant recent history and actual affected contracts. Preserve unrelated user changes and never stage secrets.
2. Identify the coherent change and its effect. Split independently understandable concerns into meaningful commits when practical; multiple commits can belong to the same integration PR.
3. Use the repository's grammar. For this collection's migrated convention, use [commit format](references/format.md) for required scope, tag, primary Gitmoji, body and experimental-surface classification. Do not impose this custom dialect on an unrelated project.
4. Distinguish semantic change pressure from permission to release. Use the release skill or existing release policy when a change affects versions or multiple packages.
5. If asked only for a message, return the message; do not stage or commit. When authorized to commit, verify the active checkout and intended index, stage only approved files or hunks, respect hooks and inspect the resulting commit. Stop on ambiguous ownership, conflicts or failed required checks.
6. Report the actual commit SHA and unresolved checks when a commit was created. Never rewrite published default-branch history or push without applicable authorization.

Use git-worktree for checkout and branch isolation, pull-request for integration scope, and release for version calculation. Existing project configuration governs automation during migration.
