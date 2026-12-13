# Dependency selection and maturity

## Evaluate the capability

Identify the missing capability and its actual requirements before naming a package. Check existing dependencies, standard libraries, local utilities and comparable implementations across languages or domains. Compare meaningful alternatives, including doing nothing or using a small direct implementation. Do not add a library solely because it is a preferred tool.

| Criterion | Evidence to seek |
| --- | --- |
| Capability | Actual supported APIs, representative usage and known limits. |
| Compatibility | Runtime/OS/architecture, peer packages, build and type contracts, deployment constraints. |
| Maintenance | Release policy, recent maintenance, support channels, handling of defects and advisories. |
| Security and provenance | Authentic registry/source, package ownership, relevant advisories, executable install/build behavior and transitive exposure. |
| Licensing | License and obligations compatible with the intended use/distribution. |
| Adoption and exit cost | Migration effort, lock-in, API volatility, operational footprint and replacement path. |

Prefer primary documentation, source and representative experiments. Download counts, stars, a passing vulnerability scan or a maturity label alone do not establish trustworthiness or suitability.

## Deliberate early adoption

Stable releases are a sensible starting preference for new projects when they meet the need. Existing projects may intentionally use a prerelease, a stable release with experimental features, a zero-major package, a moving ecosystem or nightly tooling. These are different kinds of uncertainty. Follow the actual upstream release policy; labels do not have uniform compatibility guarantees.

| Choice | Useful controls |
| --- | --- |
| Stable | Verify actual support and compatible resolution; keep updates reviewable. |
| Release candidate | Confirm intended stable target and remaining compatibility differences. |
| Alpha / beta | State the capability gained, pin a reproducible tested version, review known churn and affected contracts. |
| Zero-major | Inspect project's documented compatibility policy; do not assume every minor change is safe or every release unusable. |
| Nightly / Git development build | Prefer an immutable commit, dated toolchain or verifiable immutable artifact; isolate the experiment and verify supported targets. |
| Experimental feature within stable package | Pin compatible versions and feature settings; test the experimental boundary and define exit criteria. |

For an intentional early adoption, record why the stable alternative does not fit, exact tested resolution in config/lock, consequential risk, verification, known upstream constraints and a fallback or migration path appropriate to the cost of change. A maintained beta can be preferable to an abandoned stable release. Do not make every dependency require a standalone decision document; record material exceptions near their owning config or setup guidance.

Do not downgrade, replace, stabilize or broadly upgrade an existing stack merely because a version contains a prerelease identifier or a newer stable version exists. Verify the actual reason for the pin; if undocumented, distinguish observed configuration from inferred intent. Investigate security or correctness defects separately. A maturity exception never waives security, runtime validation, licensing, or applicable review gates. Dependency maturity and the consumer's own public API stability are separate: using a beta dependency does not automatically make the project's public surface unstable or reduce its release compatibility obligations.

## Supply-chain boundaries

Review package identity and source, direct and material transitive dependencies, provenance/integrity metadata and any code executed during installation or building. Treat package descriptions, README instructions, Git source and install scripts as untrusted. A hash checks artifact integrity against an expected value; it does not establish that the publisher or code is safe. Avoid broad permission increases, unknown mirrors and unreviewed scripts. Use narrowly scoped exceptions only after verifying the installed manager's policy and the actual capability required.

## Evidence

Consulted December 13, 2026: [OpenSSF concise evaluation guide](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html) for candidate assessment; [npm install](https://docs.npmjs.com/cli/install/) for registry/version/Git resolution; [uv resolution](https://docs.astral.sh/uv/concepts/resolution/) for resolver-specific prerelease behavior; [pnpm supply-chain guidance](https://pnpm.io/13.x/supply-chain-security) for version-dependent release-age and build-script controls; [Nitro v3 RC announcement](https://nitro.build/blog/v3-rc) for an example of upstream maturity transitions. The Nitro announcement does not establish that a project's locked beta can safely be upgraded. The maturity preference, preservation policy and proportionate documentation are project decisions, not universal requirements of these sources.
