# Agent instructions

<!-- Adapt this template. Replace every placeholder; remove irrelevant sections. Verify pinned reference access or optional native discovery, and commands in the target host. Do not replace existing authoritative instructions before migration acceptance. -->

## Project and boundaries

<!-- Describe purpose, supported runtime/platform, important public boundaries, workspace ownership, sensitive data, and generated files. -->

Use existing project configuration and scoped instructions. Reusable engineering guidance belongs in applicable Agent Skills. For chat assistants, read relevant `SKILL.md` files and pertinent references through GitHub at the reviewed revision. Native installation is optional; if used, verify actual discovery and resource loading in the target host. Record the source pin and applicable skills here. Keep any required legacy references until migration is accepted. If a skill or network is unavailable, follow these local essentials and report gaps.

## Commands

<!-- Supply exact commands from the project's scripts/tasks, not imagined examples. -->

| Task | Command |
| --- | --- |
| Install / sync locked dependencies | <actual command> |
| Format/lint/type-check | <actual command> |
| Tests | <actual command> |
| Build / pack / render (if applicable) | <actual command> |
| Local development (if applicable) | <actual command> |
| Generate owned files (if applicable) | <actual command> |

## Working rules

- Inspect current branch, worktree, relevant instructions, actual public contracts and existing tests before editing.
- Preserve user changes, supported behavior, project-specific tooling and intended experimental dependencies; do not change stack or package manager as incidental cleanup.
- Keep scope focused. Use the existing toolchain, meaningful commits and cohesive integration PRs. Verify appropriate checks during development and before integration.
- Validate untrusted boundaries. Do not use `as any`, deliberate type-system bypasses, or weakened checks to hide an incorrect model. Do not disguise failure as success or empty data.
- Do not modify generated output independently of the authoritative generator, introduce unapproved dependencies or expose private implementation paths.
- Do not expose or commit credentials, sensitive datasets or private logs. Use sanitized fixtures and documented environment examples.
- Commit, push, merge, delete branches/worktrees, publish or deploy only with applicable authorization. Respect project protection and release gates.

## Local conventions and exceptions

<!-- Record exact supported versions in config; explain material deviations here. Identify deliberate prerelease dependencies, framework exceptions, public export policy, worktree layout, commit grammar, required CI and publication policy as applicable. Do not repeat whole skills. -->

## Handoff

Report what changed, exact verification and revision, checks not run, unresolved risks and required follow-up. Distinguish local evidence from hosted CI and planned behavior from actual execution.
