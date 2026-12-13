---
name: git-worktree
description: Create, inspect, isolate, coordinate or safely clean up Git linked worktrees and topic branches. Use for parallel branch development, dirty checkouts, branch collisions, rebasing and verified post-merge cleanup; not for ordinary file edits or release publication.
---

# Git worktree

Isolate development without losing another developer's work. A linked worktree has its own checkout and index but shares repository objects and most refs.

1. Identify the repository, active directory, HEAD, index, working tree, remotes and registered worktrees. Inspect project instructions, branch ownership, existing PRs and the intended starting revision.
2. Prefer a separate worktree for independent tasks when a checkout is occupied or parallel work is expected. Use the existing convention or [lifecycle guidance](references/lifecycle.md). Never reset, stash or move another contributor's changes just to obtain a clean checkout.
3. Verify unique branch and path, explicit base and available dependencies; create only the authorized topic checkout. Use the correct directory for every later command. Do not assume environment files, dependencies or untracked fixtures carry over.
4. Coordinate shared refs and branch updates. Inspect new remote/local heads before integrating. Rebase only with authority and preserve unrelated work; do not rewrite published default-branch history.
5. Clean up only after authorization, checking integration and every remaining local/remote change, registered worktree, dependency and open PR. A merged PR is necessary evidence for its work, not proof that later commits or ignored files are disposable.
6. Report actual branch, checkout, base/head, conflicts, pending work and cleanup status.

Use pull-request for integration decisions. Do not force a branch checkout, reset or worktree removal to make an unsafe operation succeed. If tools expose only remote branches, state that no local worktree has been created or inspected.
