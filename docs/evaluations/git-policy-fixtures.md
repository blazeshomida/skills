# Git and release policy fixtures

Status: focused Git primitives exercised; policy expectations reviewed; release calculator and behavioral execution pending. See [workflow evaluation](git-release-workflows.md).

## Human policy review cases

These inputs define expected classifications for future parser, agent and release-plan tests. They are not a production parser or observed agent outputs. Unless specified otherwise, assume independent stable public packages, no dependency-induced version changes, no linked/fixed groups, and a selected release. Core starts at 1.4.0; CLI starts at 2.0.0.

| Input / actual contract | Expected decision |
| --- | --- |
| `docs: 📝 clarify setup` | Missing required scope; correct to a meaningful scope. |
| `docs(*,cli): 📝 clarify setup` | Reject mixed repo-wide and specific scope. |
| `fix(core,,cli): 🐛 handle absence` | Reject empty scope entry. |
| `feat(unstable): ✨ add preview` | Reject bare modifier. |
| `feat(core/unstable): ✨ add preview` | Reject trailing modifier; identify actual experimental surface. |
| `feat(unstable/@scope/core,cli): ✨ add preview` | Preserve scoped package identity. If actual core effect is experimental only and CLI adds stable functionality, core patch and CLI minor. Resolve actual target mapping first. |
| `BREAKING(unstable/core): 💥 replace draft API` | Core patch (1.4.1) only if genuinely confined to documented experimental behavior. |
| `feat(unstable/core,cli): ✨ expose preview` | Core patch (1.4.1), CLI minor (2.1.0) if confirmed by contract. |
| `BREAKING(unstable/core,cli): 💥 replace import contract` | Core patch if experimental-only; CLI major (3.0.0) if stable contract breaks. |
| `deprecation(core): 📝 deprecate old client` | Stable API deprecation: minor (1.5.0). |
| `deprecation(unstable/core): 📝 deprecate draft client` | Patch if confined to experimental behavior. |
| Stable breaking effect described under `fix` | Correct classification to BREAKING; never conceal incompatibility. |
| Same target has experimental breaking change and stable deprecation | Stable minor floor; confirm no other stable incompatible behavior. Separate coherent commits or use explicit target declarations. |
| Core breaking change forces incompatible CLI public behavior | CLI major even when its scope was omitted or marked experimental; reconcile declarations. |
| `chore(*): 🎉 release v1.4.1` with unrelated source changes | Do not auto-exclude; inspect metadata provenance and real diff. |
| Confirmed generated Changesets version commit titled `Version Packages` | Tool-native exception; do not create new version pressure from metadata. |
| Ordinary upgrade body names dependency versions | Allowed when meaningful; not release authorization. |
| Private starter has only documentation changes and no release declaration | No automatic publication or forced changeset. |
| Missing scope ownership, stability or affected dependency evidence | Do not compute a publishable plan; resolve ambiguity. |

## Executable release-plan fixtures (pending)

Use the actual installed calculator and action version when a project changes its release mechanism. A representative synthetic workspace should use two independent packages at the versions above, and an isolated Git baseline. Use only local version-plan/status operations; no registry credentials or publish command.

1. Add a changeset declaring core patch and CLI minor. Expect precisely the two versions 1.4.1 and 2.1.0. Check generated version-only changes in a disposable checkout if the version operation is authorized.
2. Add a dependent package with an explicit incompatible core range and a major core change. Review the installed tool's dependency propagation and updated ranges against configuration; separately check that stable public incompatibility is represented correctly in declarations. Repeat with fixed/linked groups if the project uses them.
3. Exercise private-package version/tag configuration separately from publish eligibility. Confirm empty declarations give no targets in the actual starter setup. Confirm generated commit/title/tag provenance and ensure no second calculator consumes generated metadata.
4. For simulated partial publication, use a mocked registry and local tag state: existing version plus missing tag, failed registry write, and conflicting existing tag. Assert that retries stop for reconciliation instead of republishing or moving tags blindly.

No nonempty Changesets fixture, generated version PR, registry mock or agent session was executed for this increment. Changesets CLI is not available in the current sandbox. These are test requirements, not passing evidence.

## Executed disposable Git checks

Git 2.47.3; Python 3.13.5 subprocess harness in a temporary directory; local repositories and a local bare remote only. No real repository, credentials, remote network or release command used.

| Operation | Observed result |
| --- | --- |
| Commit `feat(unstable/@scope/core,cli): ✨ add import preview` with intent-matched body bullets; inspect `git log -1 --format=%s` and `%B` | Exact Unicode subject/body round trip. This is Git storage evidence, not syntax parser validation. |
| Create topic change, independent main change, rebase topic onto main, compare `git diff` of the affected file before/after; fast-forward main | Rebased SHA differs; original commit is not an ancestor; intended patch identical and lands on main. |
| Attempt `git worktree add` for a branch already checked out in another worktree | Rejected; duplicate destination absent. |
| Modify a tracked file and create an untracked file in linked worktree; attempt ordinary `git worktree remove` | Rejected; both files preserved. |
| Restore tracked file, remove synthetic untracked fixture, create an ignored valuable file; compare `git status --short` and `git status --short --ignored` | Ordinary status empty; ignored file reported only in latter and preserved. Do not infer cleanup safety from clean status. |
| Advance a local bare remote topic from a second clone; attempt push from stale checkout using `--force-with-lease=refs/heads/topic:<old-sha>` | Rejected; concurrent remote commit preserved. |

All six checks passed on December 13, 2026. The commands demonstrate Git primitives only. They do not establish authorization handling by an agent, parser semantics, GitHub branch protection, or safe publication. Existing [evaluation requirements](git-release-workflows.md) and the high-impact release gate remain in force.
