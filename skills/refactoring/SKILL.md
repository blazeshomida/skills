---
name: refactoring
description: Improve existing code structure, readability, cohesion or maintainability while preserving observable behavior. Use for preparatory refactoring, legacy-code changes, extraction, simplification and reducing accidental complexity; not for unrequested rewrites or feature redesign.
---

# Refactoring

Make the next change easier while every supported behavior stays the same.

1. Name the change this refactoring prepares for and write down the observable contract to preserve: public exports, results, errors, state transitions, ordering, side effects, timing and compatibility.
2. Get a green baseline from the existing tests. Where they miss the affected behavior, add characterization or integration cases, labeled as observations. Record known bugs apart from guarantees.
3. Pick the smallest transformation that serves the change. To choose a transformation, seam or tradeoff, read [transformation guidance](references/transformations.md).
4. Apply it in small, reviewable steps, with the build and focused tests green after each. Put behavior-changing fixes and features in their own commits.
5. Verify every affected consumer and failure path, including public imports, generated artifacts and performance constraints.
6. Report what became easier to change, the preserved contract, tests run, intentional behavior changes and remaining risks. Stop once the change named in step 1 is unblocked.

Use testing for evidence design, software-design for architecture and code-safety for correctness-sensitive obligations. A rewrite, optimization or compatibility break is a separate change with its own contract.
