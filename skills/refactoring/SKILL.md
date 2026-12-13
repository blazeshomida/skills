---
name: refactoring
description: Improve existing code structure, readability, cohesion or maintainability while preserving observable behavior. Use for preparatory refactoring, legacy-code changes, extraction, simplification and reducing accidental complexity; not for unrequested rewrites or feature redesign.
---

# Refactoring

Make the next change easier without accidentally changing supported behavior.

1. Identify the actual reason to change and the observable contract to preserve: public exports, results, errors, state transitions, ordering, side effects, timing and compatibility where relevant.
2. Establish a working baseline with the existing tests. If evidence is weak, use minimal characterization and integration cases around the affected behavior. Separate known bugs from intended guarantees.
3. Compare the current design and a smaller alternative. Use [transformation guidance](references/transformations.md) to identify safe steps, seams and tradeoffs. Avoid extracting merely similar syntax or moving files for aesthetic consistency.
4. Apply small, reviewable transformations; keep the code buildable and focused tests green when practical. Separate behavior-changing fixes and features from structural steps, even if they belong in the same integration PR.
5. Verify consumer-facing behavior and relevant failure paths. Inspect public imports, generated artifacts, performance constraints and downstream use where affected.
6. Report what became easier to understand or change, preserved contracts, tests, intentional behavior changes and remaining risks. Stop when the material objective is met.

Use testing for evidence design, software-design for architectural judgment, and code-safety for correctness-sensitive obligations. If those skills are unavailable, follow project contracts and existing tests. A rewrite, optimization or compatibility break is not automatically a refactoring.
