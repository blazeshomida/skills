# Resolution, upgrades and reproducibility

## Distinguish declared intent from actual resolution

A manifest declares dependency constraints. A catalog can centralize those constraints. The lockfile records a selected dependency graph for a given manager and supported environment; platform-specific selections, interpreter/runtime, native builds and optional groups still matter. A registry tag such as latest or next may move. Do not treat a range, tag or branch name as a reproducible immutable version.

Prefer the project's existing package manager, version, workspace boundaries and lockfile. Use the declared direct dependency or workspace catalog rather than editing transitive entries by hand. In a library, public dependency ranges and peer contracts serve consumers; do not replace all ranges with exact versions just to achieve local reproducibility. For applications and development tools, keep the lock and tested environment consistent. For intentional prerelease or nightly adoption, prefer a reproducibly pinned selection and avoid silently following a moving channel.

## Resolver-specific behavior

- pnpm: inspect workspace catalogs, package manifests, overrides, peerDependencyRules, aliases, lockfile and installed manager version together. `catalog:` is a reference to a declared range, not necessarily an exact pin. Frozen installation checks lock consistency according to the installed manager; use the project's supported frozen command in verification. Inspect version-dependent script permissions, release-age/trust policy and override syntax before changing settings.
- uv: inspect pyproject.toml, Python constraints, sources/indexes, dependency groups, extras, workspace and uv.lock. Prefer `uv sync --locked` and `uv run --locked` in a compatible locked project. Locked checks for required lock updates; frozen skips the freshness check and is not interchangeable evidence. Understand uv's prerelease policy and scope any override to the actual requirement. A universal lock does not mean every wheel or platform has been installed or tested.
- Other managers: inspect actual npm, Deno, Cargo or other resolver behavior and project policy. Do not translate lockfile semantics or prerelease range behavior mechanically between ecosystems. Cargo lock behavior for applications versus downstream library consumers differs from a local locked build.

Existing Vite+ starters use a Vite alias to the integrated core, with peer exceptions and some Vitest overrides. These are coupled compatibility choices, not evidence that arbitrary peer combinations are supported. Prefer the compatible toolchain set; inspect actual installed versions, upstream migration notes, and consumer builds. Do not independently update the alias or runner without checking the others. A peer-warning exception does not prove compatibility or justify global peer-check suppression.

## Change procedure

1. Establish the baseline and reason for the change; record actual manifests, lock and tool/runtime versions. Review upstream release notes, compatibility constraints and known issues.
2. Plan a targeted direct or transitive fix. Group tightly coupled ecosystem migrations when they must change together. Use overrides only with a clear scope, reason, verification and removal condition. Prefer an upstream fix to a permanent blanket workaround.
3. Before installation, inspect executable scripts and sources; use the project's trusted configuration and approved permissions. Do not execute unknown packages to inspect their documentation. If native build scripts are necessary, allow only the reviewed requirement under the installed manager's policy.
4. Update authoritative configuration through the manager and inspect the complete graph delta, including unexpected transitive changes, peer variants, native artifacts and registry sources. Never commit unrelated lockfile churn. Do not use a non-frozen CI install to hide stale committed declarations.
5. Verify a fresh locked setup and relevant runtime/type/test/build/pack behavior, including actual downstream consumers and supported platforms where applicable. Record unresolved warnings, audit coverage and compatibility gaps. Use the old verified graph and project rollback plan if a migration fails; do not silently modify user data or credentials.

For vulnerabilities, establish affected versions and actual graph, supported remediation, reachability/impact where evidence permits, and consequences of the proposed fix. A zero-advisory report applies to the tool's data, scope and time, not universal safety. For private indexes, validate source routing and avoid exposing tokens or resolving internal names from untrusted public sources.

## Evidence

Consulted December 13, 2026: [pnpm catalogs](https://pnpm.io/catalogs), [settings](https://pnpm.io/settings), [install](https://pnpm.io/cli/install), [uv locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/), [uv resolution](https://docs.astral.sh/uv/concepts/resolution/), [uv indexes](https://docs.astral.sh/uv/concepts/indexes/), [Vite+ upgrade guidance](https://viteplus.dev/guide/upgrade-project), and [npm install](https://docs.npmjs.com/cli/install/). Current pnpm security settings may differ from older versions; do not copy current syntax into pinned projects without checking support. The Vite+ alias/override example comes from inspected project manifests and lockfiles, not a universal compatibility endorsement.
