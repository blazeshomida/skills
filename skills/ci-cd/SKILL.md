---
name: ci-cd
description: Design, configure, review or troubleshoot CI/CD pipelines, automated checks, build and test jobs, caches, artifact provenance, workflow permissions and deployment gates. Use for automation and reproducible verification decisions, not ordinary test authoring or actual release execution alone.
---

# CI/CD

Automate meaningful evidence and controlled delivery, not merely a passing status.

1. Inspect project commands, runtime and toolchain, lockfiles, actual workflows, trigger trust, required checks, artifact owners, environment gates and deployment authorization. Identify what each job proves.
2. Use existing commands and the smallest meaningful set of checks. Separate read-only validation of untrusted changes from privileged release or deployment workflows. Consult [pipeline design](references/pipelines.md).
3. Pin compatible runtimes, dependencies and action sources; install against the intended lock and choose representative platform/runtime matrices by support obligations. Preserve intentional prerelease tooling and verified framework exceptions. Never weaken checks or security policy to make CI green.
4. Design cache keys and artifact boundaries using [build evidence](references/evidence.md). Treat untrusted inputs, code, actions, artifacts and caches as untrusted; use least privilege, restricted secret handling and explicit trust transitions.
5. Verify actual workflow syntax, relevant failure paths, job execution and artifact outputs in a safe authorized environment. A dry run or local command is not evidence of hosted execution, and a cache hit is not a test pass.
6. Require applicable authorization and gates for deployment or publication. Define target identity, concurrency, health checks, failure handling and rollback or corrective-release policy; verify actual effects before reporting success.

Use testing for evidence design, dependency-management for resolution and release for versioning/publication. Report exact revisions, commands, job outcomes, blocked checks and unresolved risk. No operational endorsement from static workflow inspection alone.
