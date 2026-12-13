# Build, cache and artifact evidence

## What are we proving?

A locked dependency setup constrains resolution. A repeatable build can still depend on OS, architecture, toolchain, environment, native tools, timestamps and external resources. A reproducible build in the strict Reproducible Builds sense recreates bit-for-bit identical specified artifacts from specified inputs and environment. Do not claim that property from a lockfile or one successful build.

Capture source revision, actual runtime/tool versions, lock and config, selected build target, material environment inputs (not secret values), relevant artifact identity/hash and actual check outputs. Test representative supported platform combinations rather than declaring a platform supported without evidence. SLSA provenance describes how an artifact was built; provenance alone does not demonstrate that the source or artifact is correct.

## Caching

Cache only when the task is safe to reuse and the key represents all consequential inputs. Separate package download caches from built outputs and test results. Account for source/config/lockfiles, target platform, toolchain and relevant environment, task dependencies and generated outputs. Excluding generated files from inputs is appropriate only if their authoritative sources and generator dependencies are captured. Do not cache secrets, environment files, private datasets or live state. Prefer noncached mutating formatting tasks and explicitly review tasks that read/write overlapping outputs.

Treat cache content as untrusted across privilege boundaries. Do not let untrusted jobs poison trusted release inputs; use supported platform access restrictions and isolate or verify provenance before reuse. A restored output may save time but is not independent evidence of execution. Report when results were reused, and require fresh checks where cache correctness is uncertain or policy requires it.

For example, the inspected Vite+ starter task definitions keep formatting uncached, use task input tracking with exclusions and combine check/test/pack or build in ready tasks. These are useful prior art, not proof that every excluded file or cache key is correct. Validate the actual task graph, environment and cold/warm behavior before claiming cache safety.

## Verify automation

- Inspect workflow syntax and effective inputs with the project's supported tools. Test job failure propagation, required checks and conditions; prevent silently skipped required work.
- Run representative fresh and cached builds where relevant; compare outputs or consumer behavior. If strict reproducibility is required, compare the specified artifacts byte-for-byte under independently reconstructed environments.
- Inspect real artifact contents, exported declarations or client/server bundles, not just file existence. Use sanitized fixtures for sensitive configuration. Validate registry/deployment outputs only when authorized.
- Record hosted run/step status and exact revision separately from local execution. Distinguish syntactic validation, local checks, observed CI execution, artifact verification and production smoke checks.
- Report partial deployments or artifact inconsistencies as unresolved; do not fabricate completion. Investigate actual state before retrying.

## Sources

Consulted December 13, 2026: [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/), [SLSA getting started](https://slsa.dev/how-to/get-started), [GitHub Actions caching](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching), and [uv caching](https://docs.astral.sh/uv/concepts/cache/). Project task observations derive from pinned starter tooling/tasks.ts files. The reference provides review criteria; no SLSA level, reproducibility guarantee or cache correctness is asserted for those repositories.
