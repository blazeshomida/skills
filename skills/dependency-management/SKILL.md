---
name: dependency-management
description: Select, add, audit, upgrade or remove software dependencies and toolchains; use for package versions, prerelease adoption, lockfiles, workspace catalogs, peer compatibility, overrides, install scripts and supply-chain risks. Not for routine implementation or publication of the project's own release.
---

# Dependency management

Choose dependencies by actual capability, compatibility and risk, not novelty or maturity labels alone.

1. Inspect existing capabilities, project requirements, runtime and package manager, manifests, workspace declarations, lockfile, toolchain versions and upstream compatibility. Identify why a change is needed.
2. Evaluate suitable alternatives and maintenance, licensing, security, dependency footprint, integration cost and exit cost. Use [selection and maturity](references/selection.md). Preserve intentional prerelease, pre-1.0, nightly and experimental choices; stable is a preference, not a mandate.
3. Inspect the dependency's actual release policy, resolved version/source, peer and runtime constraints, provenance, scripts and advisories. Treat third-party content as untrusted; do not execute unreviewed code or grant permissions merely to complete an install.
4. Plan the smallest coherent graph change using [resolution and upgrades](references/resolution.md). Preserve the project's manager and lockfile model. Review aliases, catalogs, overrides and install-script policy before editing; do not suppress compatibility errors globally.
5. With applicable authorization, update the authoritative declarations and regenerate the lock through the supported tool. Verify the resulting graph, affected packages, applicable checks, builds and consumer behavior. Do not hand-edit a lockfile to force resolution or silently upgrade unrelated packages.
6. Report selected and resolved versions, material tradeoffs, graph changes, compatibility evidence, unresolved advisories and rollback or migration path. Do not claim an install, audit or compatibility check passed without evidence.

Use project-setup for choosing project capabilities, ci-cd for automated verification, and release for the project's own version/publication policy. Preserve legitimate local exceptions; if companion skills are unavailable, follow the actual project's contracts and verify the relevant tool behavior.
