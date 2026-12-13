# Contextual tooling preferences

These preferences carry forward the legacy standards and migration decisions. They guide new projects when requirements fit; existing project configuration and intentional exceptions take precedence. Do not install every preferred tool. Inspect current upstream docs for the installed version before applying commands or settings.

## Runtime and development tools

| Context | Preferred starting point |
| --- | --- |
| Non-Deno JavaScript/TypeScript | TypeScript, pnpm and Vite+ where compatible; use integrated formatting, linting, testing and build/pack capabilities. |
| Deno project | Native Deno tasks, formatting, linting, checking, testing and lockfile; add Node ecosystem tooling only for a demonstrated compatibility need. |
| Python application/library/research | uv, Ruff, strict Pyright, pytest when appropriate; retain existing unittest or other test framework if it meets the need. |
| Rust | Cargo, rustfmt, Clippy, project tests; respect edition, minimum supported version and intentional toolchain pins. |
| Multi-package workspace | Existing package manager/workspace tasks; add Turbo or other orchestration only when task graph, caching or scale warrants it. |
| Documentation or skills repository | Actual documentation validation and rendering; no unnecessary application entrypoint, runtime or build output. |

Vite+ integrates several tools. Inspect the installed versions, Vite/Vitest aliases, task definitions, and peer compatibility together before changing one. `vp check` includes type checking only under the appropriate effective configuration; verify actual type diagnostics rather than assuming any lint command type-checks. Preserve explicit type checks if integrated checks do not cover the contract. Use Vite+ build for applications, pack for libraries/standalone executables where supported, and its pack configuration instead of duplicating tsdown configuration when that integration owns packaging. Check generated exports and packed consumer imports. Current Vite+ docs may describe a newer integrated runner than the pinned project; do not blindly copy current migration commands.

Python tools need to use the declared interpreter, selected dependency groups and environment. A configured strict Pyright mode does not imply a checker is installed or has run. Prefer the existing reproducible commands, not a global checker against an unrelated interpreter.

## Application capabilities

| Capability, when needed | Preference or alternative |
| --- | --- |
| React application | React, React Compiler where supported, TanStack Start when its full-stack framework capabilities fit. |
| Static/client-only application | Use a suitable smaller client build and routing arrangement; do not require Start, Nitro or a server. |
| Alternative framework | Next.js for concrete platform/ecosystem fit; SolidJS for fine-grained reactivity; Astro when its content/site architecture fits, not solely for duplicating available content collections. |
| UI composition and styling | Tailwind CSS and shadcn/ui with compatible Base UI where appropriate; Motion for relevant animation. |
| Async server state | TanStack Query. |
| Client state | TanStack Store; local component state may suffice. |
| Forms | TanStack Form when form complexity warrants it. |
| Complex state machines | XState only when explicit machine semantics and tooling provide value; model simple states directly. |
| Backend/database and auth | Convex and Clerk when actual backend/auth requirements justify them. |
| Validation and environment | Valibot and t3-env when compatible; actual boundary checks and secret isolation still required. |
| Editors and highlighting | CodeMirror and Shiki when those capabilities are needed. |
| Research or interactive charting | Plotly for Python research and TanStack Charts as a React candidate; choose by interaction, data volume, accuracy and rendering requirements. |
| Package release | Existing Changesets or verified commit-driven policy; git-cliff for appropriate Git-history changelog ownership. Use release skill; do not install both to write the same artifact. |

Do not treat maturity as a universal eligibility gate. A supported project may intentionally depend on alpha, beta, release-candidate, pre-1.0 or nightly tooling; see dependency-management for selection and risk controls. Use the installed framework version's compatibility guidance and real build evidence. For TanStack Start, preserve the documented project-specific `verbatimModuleSyntax` exception and verify client/server boundaries.

## UI preference boundary

Project setup owns capability and dependency choices, not visual tokens or component behavior. Use the available visual-design skill for new-product visual preferences, web-ui for preset application and component implementation, interaction-design for behavior, and accessibility for applicable requirements. Preserve the actual project configuration and local instructions. If a design skill is unavailable, do not guess preset attributes or migrate an existing theme; use verified project components and request or document material design decisions. The branch-specific preset observations and unresolved decoding check are recorded in the migration manifest. No visual skill is required to maintain existing compatible build settings.

## Research basis

Accessed December 13, 2026. [Vite+ guide](https://viteplus.dev/guide/), [check](https://viteplus.dev/guide/check), [upgrade](https://viteplus.dev/guide/upgrade-project), [migration](https://viteplus.dev/guide/migrate), [Deno configuration](https://docs.deno.com/runtime/fundamentals/configuration/), [Ruff configuration](https://docs.astral.sh/ruff/configuration/), [Pyright configuration](https://github.com/microsoft/pyright/blob/main/docs/configuration.md), [pytest integration](https://docs.pytest.org/en/stable/explanation/goodpractices.html), [TanStack Start setup](https://tanstack.com/start/latest/docs/framework/react/build-from-scratch), [shadcn CLI preset guidance](https://ui.shadcn.com/docs/changelog/2026-03-cli-v4). Specific application-stack preferences are project choices from the pinned tooling standard and migration decisions, not independently demonstrated optimal choices for every project.
