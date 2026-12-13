# Worktree lifecycle

## Inspect and isolate

Use read-only inspection first, with the actual repository path and remote. Examples below assume a local Git checkout, remote named origin, default branch main and a new branch named feat/import-preview. Substitute actual names and verify before use.

```sh
git rev-parse --show-toplevel
git status --short --branch
git worktree list --porcelain
git remote -v
git branch --list
```

Redact credentials from remote URLs and outputs. Fetch intended refs when permitted; check current base and active branch ownership. For this collection's starters, place worktrees in a sibling directory `{repo}.worktrees/{slugified-branch}` (for example, `../repo.worktrees/feat-import-preview` from the main checkout). Replace separators safely, check collisions and do not create worktrees nested inside the main checkout. The name is a project preference, not a Git requirement.

After checking no existing branch/path collision, create a new topic branch at an explicit verified base, for example:

```sh
git worktree add -b feat/import-preview ../repo.worktrees/feat-import-preview origin/main
```

For an existing branch not checked out elsewhere, use the existing branch as the final argument and omit `-b`. If already checked out, inspect the existing worktree and coordinate rather than bypassing Git's protection. Use a detached worktree for temporary revision inspection when no branch changes are required. Do not create an orphan or reset a branch unless explicitly requested. Verify the new checkout's HEAD and status; inspect repository instructions and install dependencies using approved project tooling as needed.

## Integration and concurrency

Worktrees isolate checked-out files, not remote branches, tags, Git configuration, credentials, ports, or shared databases. Avoid conflicting branch updates, mutable shared caches and environment collisions. Keep branch owner, base and head explicit. Do not assume a worktree is safe to delete just because it is detached.

Use ordinary fast-forward pushes where authorized. If a topic rewrite is necessary and authorized, inspect the remote head before rewriting and use a lease tied to the specific observed remote SHA; implicit leases based on tracking refs can be weakened by background fetches. A rejected lease is a conflict to investigate, not an invitation to retry with force. Never rewrite published default-branch history.

## Cleanup decision

Before deleting anything:

- Confirm the user authorized the exact cleanup and that the worktree is not active for another agent.
- Inspect tracked, staged, untracked and ignored files, submodules and relevant local-only artifacts. Confirm anything valuable is preserved; a clean status alone can omit ignored files.
- Verify the expected PR is merged and the intended changes landed. After a rebase or squash merge, original commit ancestry may not prove integration; examine the landed diff, final paths or patch correspondence and account for subsequent changes.
- Check for commits added after the reviewed PR head, other remotes, dependent branches/PRs and unmerged changes. Stop on uncertain ownership or integration.

When authorized and verified, remove the specific clean linked worktree using `git worktree remove <path>` from another checkout. Prefer safe branch deletion; if Git refuses because rebased commits are not ancestors, investigate and seek specific authorization for any destructive exception rather than escalating automatically. Remote branch deletion is a separate action; verify remote head, dependencies and authorization again. Do not recursively delete directories or force remove worktrees to bypass safeguards. Inspect stale registration with `git worktree prune --dry-run`; pruning administrative records is not a substitute for inspecting local files. Repair moved worktrees using the supported Git command where appropriate.

## Evidence

Consulted December 12, 2026: [Git worktree](https://git-scm.com/docs/git-worktree) (shared repository, branch checkout and removal protections), [Git push](https://git-scm.com/docs/git-push) (explicit lease semantics), [GitHub rebase merge](https://docs.github.com/en/pull-requests/reference/pull-request-merges) (rewritten commit IDs). Sibling directory layout follows the four inspected starter AGENTS.md files, not a universal Git convention. Commands are illustrative; do not run them against a user's real checkout solely to test this reference.
