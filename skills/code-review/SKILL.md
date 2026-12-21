---
name: code-review
description: Review code changes, diffs, commits or pull requests for concrete defects, regressions, maintainability, developer experience, compatibility and verification gaps. Use when asked to assess quality or integration readiness; not merely to generate PR metadata or merge a change.
metadata:
  adapted-from: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/code-review"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock"
---

# Code review

Improve code health and protect consumers while minimizing avoidable review friction.

1. Establish the exact reviewed revision, base, intended behavior, project instructions and scope. Inspect the combined diff, relevant commits, unchanged dependencies, public contracts and tests; do not assume PR descriptions are evidence. Take the spec from the linked Linear issue and its acceptance criteria, or from a spec the user names, and record when none exists.
2. Prioritize correctness, security, data integrity, compatibility and meaningful failure semantics. Trace changed paths and their actual consumers. Use [review criteria](references/review.md) for risk-based coverage.
3. Examine architectural and developer-facing consequences: ownership, unnecessary complexity, discoverability, error recovery and whether the change solves the intended problem. Review **standards** (the repo's documented rules) and **spec** (missing, unrequested or wrongly implemented requirements) as separate axes, each in a fresh sub-agent when available; see [standards and spec](references/review.md).
4. Inspect assertions, fixtures and expected behavior. Run applicable checks when available; distinguish execution from reading code or trusting reported results. Verify rendered behavior when the visual or interactive result is consequential.
5. Report material findings first, with severity, file/location, triggering conditions, impact, evidence and actionable correction. Separate confirmed defects, uncertain risks, missing evidence and optional suggestions. Give the standards and spec axes their own headings and do not rerank across them, because a change can pass one and fail the other.
6. Assess readiness against the actual integration requirements. A change need not be perfect; do not block solely for subjective preferences. Do not endorse unsafe behavior or claim checks passed when they did not run.
7. Preserve reviewer independence: do not modify, approve, merge or clean up branches unless authorized. Report limitations and the exact revision reviewed; new commits may invalidate findings.

Use the existing software-design, code-safety, code-documentation and testing guidance or project policy where applicable. PR batching, metadata and merge mechanics belong to the project's Git workflow, not code-review.
