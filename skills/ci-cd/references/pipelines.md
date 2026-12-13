# Pipeline design and trust boundaries

## Match the jobs to the contract

| Project | Typical applicable gates |
| --- | --- |
| Skills / documentation | Structural validation, links, relevant formatting and actual rendering when needed. |
| Application | Static checks, focused and integration tests, production build, applicable browser/client-server checks. |
| Library / CLI | Static checks, tests, pack/build, public declarations/exports, actual packaged consumer smoke test. |
| Research / data | Static checks, deterministic fixtures, data integrity and provenance; avoid private dataset exposure. |
| Workspace | Root shared checks plus relevant package-local build/test/consumer edges; use dependency-aware ordering. |

Choose from actual project tasks, not a mandatory template. Run focused checks during development; run the applicable integration gate on the reviewed source. Consolidate duplicated checks when evidence is equivalent. A Vite+ check task may cover formatting, linting and types if configured, but verify the exact installed implementation. A Python configured type checker still needs an executed checker. Prefer non-mutating checks in CI; do not hide drift through auto-fixes. Pin the supported runtimes/managers, enforce lock consistency and use the project's package-specific configuration. Do not invent a build for a docs-only project.

## GitHub Actions security

- Use least-privilege workflow/job token permissions; ordinarily read-only for change validation. Give write permissions or identity-token access only to the specific authorized job that needs them.
- Prefer full verified commit SHA pins for external actions where supported; keep update/security maintenance explicit. Inspect the upstream repository and action implementation, not just a copied SHA or tag.
- Run untrusted pull-request code without privileged credentials. Do not check out and execute untrusted head code in a privileged pull_request_target or workflow_run context. Use trusted workflows and validate any cross-workflow artifact or metadata before privileged use. Never interpolate untrusted event text directly into executable shell source; pass it as data and validate its use.
- Do not print secrets or store them in caches, artifacts or client output. Use trusted publishing/short-lived scoped credentials where the project and registry support them; actual authorization and trust configuration must be verified separately.
- Protect deployment environments and approval gates. Pin or verify workflow inputs and refs. Do not grant new repository, cloud or registry access just to exercise a workflow.

These controls are specific to the actual trust model; GitHub action inputs and defaults change over time. Check installed versions and hosting capabilities before modifying YAML. Do not infer security from workflow naming or a green badge.

## Delivery and failures

Keep release/version calculation in the release workflow. CI can produce checked artifacts; delivery should deploy the intended source/artifact to an identified authorized environment. Define health checks, rollback or corrective action, state changes and recovery boundaries. Serialize operations that conflict on the same deployment or version target. Cancel superseded validation jobs when appropriate; do not cancel in-flight non-atomic publication or migrations without understanding partial effects. Use concurrency keys scoped to the actual shared target; do not assume queuing guarantees beyond the platform's documented behavior.

On failure, inspect actual job steps, revision, logs and environment. Distinguish failed checks, skipped checks, unavailable runners, quota/billing restrictions and configuration failures. Do not re-run until green and discard earlier evidence. Preserve branch protections; local evidence may supplement hosted CI only under the project's applicable gate. No check is considered executed merely because a workflow was queued.

## Evidence

Consulted December 13, 2026: [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use), [secure pull_request_target use](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target), [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency), [Vite+ check](https://viteplus.dev/guide/check), and [uv GitHub Actions integration](https://docs.astral.sh/uv/guides/integration/github/). These are platform/tool guidance; the specific gate and deploy authority remain project decisions. Do not transplant current syntax into older installations without verification.
