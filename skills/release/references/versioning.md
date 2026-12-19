# Version classification

## Compatibility contract

Use [Semantic Versioning 2.0.0](https://semver.org/) where the project declares a SemVer public API. Determine compatibility from actual supported behavior, not just whether source code compiles. Include exported APIs, CLI, routes, configuration, data formats, documented defaults, supported runtimes and promised operational behavior when part of that contract.

| Stable v1+ change | Pressure |
| --- | --- |
| Incompatible public change or removal | major |
| Backward-compatible public functionality | minor |
| Mark public functionality deprecated | minor |
| Backward-compatible bug fix | patch |
| Compatible performance improvement | patch by project convention, unless impact warrants a higher bump |
| Internal, test, documentation or tooling work | patch pressure by project convention if releasing it; no automatic publication |
| Work confined to documented experimental surface | patch by project convention; no discount to stable impact |

A stable API deprecation requires minor pressure even without removal; an earlier version of this policy assigned patch, which is corrected here. A security fix, dependency change, or optimization that breaks a stable contract requires breaking classification, not a lower tag.

For initial development at major zero, SemVer does not promise a stable public API. Document the project's actual pre-1.0 compatibility and bump policy; do not automatically assume either that all breaking changes require v1.0.0 or that existing consumers can be broken without notice. Establish stable API and 1.0.0 intent explicitly.

For prereleases use an underlying intended normal version (e.g. `2.0.0-rc.1` for the next breaking stable release), appropriate channel and explicit compatibility expectations. Prerelease does not erase the underlying change impact. Build metadata does not change version precedence.

## Multiple targets and unstable surfaces

Compute impact for each released package or fixed-version group. Check changed public surfaces and dependency compatibility, including internal ranges, fixed/linked release groups and package metadata. Take the highest applicable change pressure for each target; a fixed-version group follows its declared policy. Do not assume that every package in a monorepo has the same impact.

Experimental status must be established by documented contract or project policy. In the accepted human commit reference convention, `unstable/` qualifies an individual comma-separated scope entry; package names and local scope-to-target mappings must remain intact. Stable changes override the discount for that target. For example, breaking an experimental core interface but adding compatible stable CLI behavior may imply core patch and CLI minor, subject to real dependency effects. If the CLI contract breaks, CLI needs major pressure. Split coherent commits or supply explicit per-target declarations when title grammar alone cannot accurately classify a mixed change. The highest stable impact on a target cannot be reduced by an experimental prefix elsewhere. Resolve dependency-induced effects using the actual public contract and configured dependency/group policy. Where scope-to-target mapping, stability or actual impact is unknown, defer the computed plan for review instead of guessing. Do not enable a new parser rule until it is verified.

Distinguish three decisions: compatibility pressure, the authoritative version plan, and permission to publish. A private starter can have changes without any release target. A private application can intentionally have a version/tag policy without being publishable. For example, on independent v1+ public packages with no dependency/group effects, an experimental-only core change at `1.4.0` has patch pressure (`1.4.1`) and a stable CLI addition at `2.0.0` has minor pressure (`2.1.0`). These are expected versions if those releases are selected, not an instruction to create them. A stable CLI removal instead needs `3.0.0`; a stable core deprecation needs `1.5.0`. When the actual dependency graph changes, inspect the calculator's plan and version constraints rather than assuming those independent-package results.

Classify against the last applicable released source/version and reconcile pending declarations, reverts, release metadata and previously released changes. A tag or commit may provide evidence but does not establish that a version must be published. Changesets release plans are authoritative when configured; commit labels still communicate intent and should not conceal conflicts. For a commit-driven mechanism, review the parser and computed plan before mutating versions.

## Evidence and policy

Consulted December 12, 2026: SemVer specification, particularly rules 4–9 and 11, establishes initial development, stable bump requirements, deprecation, prerelease precedence and immutable released content. The legacy versioning standard supplies custom commit pressure and experimental-surface conventions; those are local policy, not SemVer requirements. Per-entry unstable scope semantics and corrected deprecation classification were accepted for human-facing reference use on December 14, 2026; actual release engines remain subject to their own contracts. SemVer 2.0.0 rule 7 requires minor pressure for stable public deprecation. Rechecked December 13, 2026. Parser integration, nonempty package release plans and any affected consumer authority transition remain subject to verification; the worked examples are policy expectations, not executed Changesets results.
