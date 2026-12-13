---
name: release
description: Classify version impact, plan or verify a software release, manage Changesets or commit-driven release workflows, changelogs, prereleases, tags and artifact consistency. Use for actual compatibility and publishing decisions, not ordinary commit drafting or unrelated CI work.
---

# Release

Versions describe compatibility; publication is a separate authorized operation. Released artifacts must be attributable to an exact source and version.

1. Inspect the actual package manifests, public contract, released versions, tags, changelog ownership, version calculator, publish target, required checks and automation. Identify every affected release target and its stability policy.
2. Classify actual change impact using [versioning](references/versioning.md). Resolve dependent package impacts and stable versus experimental effects. Do not infer compatibility solely from commit tags.
3. Select the project's existing authoritative calculation mechanism; use [release workflows](references/workflows.md). Do not combine independent calculators, replace existing Changesets or invent tag formats as incidental changes. Use the [changeset template](assets/changeset.md) only in an applicable Changesets project.
4. Prepare a release plan with exact revision, target versions, validation, expected artifacts, generated-file ownership, prerelease channel and publishing authorization. Prepare user-facing [release notes](assets/release-notes.md) where useful.
5. Before any version mutation, push, tag, release creation or publication, establish the scope of authority and required gates. Preview and verify the release plan and artifacts without publishing first. Do not enable publication for private starters or request credentials merely to test a workflow.
6. Execute only the authorized steps under the project's actual release mode. Verify registry/host, tag, source revision, manifests, artifacts, changelog, notes and applicable consumer smoke checks. On partial failure, inspect actual state before retrying; never assume publication is atomic or overwrite released content.

Use git-commit for title grammar and pull-request for integration. Report proposed versus completed changes, evidence, exact versions and any incomplete release effects. No operational endorsement from static guidance alone; verify high-impact workflows in isolated fixtures before relying on them.
