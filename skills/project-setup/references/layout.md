# Project configuration and ownership

## Choose the smallest useful layout

Start from the current project or a suitable verified starter; do not impose a universal directory tree. Identify application entrypoints, packages and consumer imports, build inputs, generated outputs, test ownership and runtime boundaries. Keep code that changes together near its owner. Use root orchestration for genuinely shared commands; retain package-local build, test and runtime constraints. Private implementation names are conventions, not access-control guarantees.

| Configuration | Owner |
| --- | --- |
| Runtime, package manager, dependency graph | Manifest, workspace catalog and lockfile; version/engine configuration. |
| Compiler, lint and formatter | Actual config and applicable package overrides; use the installed tool's supported options. |
| Development, test, build and pack commands | Project tasks/scripts and documented entrypoints. |
| Public interface | Package exports, declarations, executable entrypoints and consumer tests. |
| Generated routes, clients, reference docs and package output | Source inputs and generator configuration; regenerate via documented command. |
| CI/deployment | Project workflow and environment config; release authority remains with release workflow. |
| Shared reusable practice | Applicable installed skills; local overrides and unavailable-skill essentials in AGENTS.md. |

Do not edit generated outputs independently of their inputs unless the project explicitly requires and verifies that workflow. Distinguish committed generated artifacts from ignored output and caches. Do not delete or regenerate user-owned data, credentials, fixtures, or lockfiles incidentally. Keep environment examples nonsecret and validate required configuration at the correct boundary. Avoid placing server-only code or secrets in client bundles.

## Agent instruction design

Start from the asset in this skill, not a wholesale copy of every engineering standard. Inspect the actual repository root, package directories, discovered skill locations and supported agent host conventions. Nested AGENTS.md files may have more specific scope in compatible hosts; verify precedence and discovery rather than assuming universal behavior. Keep instructions practical when offline: exact commands, local boundaries, critical correctness and authorization rules. Use skill names and verified installed locations; do not assume sibling skills are installed or use broken links to legacy files. Retain required legacy policy until the migration's acceptance checks pass.

A template is not a finished instruction file: replace placeholders, remove irrelevant sections, test actual commands and ensure required guidance is accessible from the consumer environment. For a private starter, keep publication disabled and remove publish instructions unless supported. Do not introduce release automation simply because a template includes a release section.

## Setup acceptance

Use a clean disposable checkout/environment when possible. Verify declared runtime and package manager, manifest/lock consistency, installation under the correct permissions, checks, tests, builds and imports appropriate to the project. Check generated outputs and relevant client/server boundaries. Avoid exposing credentials or using real deployment targets for setup verification. Document supported platforms, exact commands, intentionally experimental components, unresolved compatibility and missing checks.

## Sources

[AGENTS.md](https://agents.md/) describes project-specific and nested agent guidance; actual host behavior must be verified. [pnpm catalogs](https://pnpm.io/catalogs) documents reusable workspace ranges; [uv project structure](https://docs.astral.sh/uv/concepts/projects/layout/) and [pytest integration](https://docs.pytest.org/en/stable/explanation/goodpractices.html) illustrate Python package and test layout. Legacy agent template provides inherited scope, checks and safety rules. The ownership table is a synthesis, not a mandatory filesystem layout.
