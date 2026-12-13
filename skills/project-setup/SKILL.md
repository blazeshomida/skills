---
name: project-setup
description: Initialize, adapt or audit software project structure, runtime and tooling choices, repository configuration, development commands, generated-file ownership and AGENTS.md instructions. Use for project setup and infrastructure decisions, not routine coding, visual styling, dependency upgrades alone or release execution.
---

# Project setup

Build the smallest useful development environment for the actual product and its consumers.

1. Identify product shape (application, package, CLI, research, documentation, or workspace), runtime and deployment constraints, supported platforms, public boundaries, development needs and project instructions. Inspect existing manifests, lockfiles, configs, commands and templates before selecting tools.
2. Compare existing capabilities and suitable alternatives using [tooling choices](references/tooling.md). Preserve intentional experimental tooling, runtime constraints and framework exceptions. Do not change package manager, framework or stack as incidental cleanup.
3. Assign configuration and generated-file ownership using [project layout](references/layout.md). Keep exact versions, scripts and checks in project configuration. Prefer established entrypoints and minimal tooling over speculative infrastructure.
4. Establish reproducible setup, representative tests, applicable type/lint checks and build or package verification. Follow dependency-management for adoption and ci-cd for automation where available. Do not add app build steps to a documentation-only repository.
5. Adapt [agent instructions](assets/AGENTS.md) to the actual repository. Include exact commands, scoped overrides, skill discovery and offline essentials; remove unused sections and placeholders. Preserve applicable legacy standards until migration acceptance.
6. Verify a representative fresh setup, relevant consumers and outputs where authorized and feasible; record what ran and what remains unverified. Do not publish, deploy or enable new services merely to scaffold a project.

Project preferences are defaults, not mandates. Use software-design for internal architecture, language skills for semantics, and release for versioning and publication. If companion skills are unavailable, follow the actual project constraints and validate relevant behavior.
