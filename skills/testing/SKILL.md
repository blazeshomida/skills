---
name: testing
description: Design, write, audit or run software tests; use for test-driven development, regression and characterization tests, test strategy, coverage gaps, property-based tests and verification of behavior changes. Not for merely reporting an already verified status or editing prose.
---

# Testing

Build evidence that meaningful behavior satisfies an independent expectation. A green suite is not proof of correctness.

1. Inspect requirements, public contracts, existing tests, fixtures, tooling and baseline. Identify observable outcomes, risks and what would count as failure. Distinguish intended behavior from observed legacy behavior.
2. Select the smallest useful test boundary and complementary integration or consumer scenarios. Use [test design](references/strategy.md) to choose assertions, cases, doubles and failure-path coverage.
3. For meaningful executable changes, prefer an incremental test-first cycle: choose a contract, show the test fails for the intended reason, make the smallest coherent implementation pass, then improve structure while keeping tests green. For a defect, reproduce before fixing where feasible. Record when this sequence cannot be demonstrated.
4. Verify positive, negative and boundary cases according to risk; control external state and randomness. Independently derive expected results. Never weaken an assertion, skip a case, or accept a changed snapshot simply to obtain green.
5. Run focused checks during development and the applicable broader suite, type checks and integration checks at integration boundaries. Use [verification guidance](references/verification.md) to interpret results and investigate evidence quality.
6. Report exact checks, scope, revision, outcomes, skips and missing evidence. Distinguish inspected code, executed tests, human usability, and proof obligations.

Use debugging for causal investigation, refactoring for behavior-preserving transformations, and code-safety or project policy for actual correctness guarantees. Prefer the existing toolchain; do not introduce new test dependencies without a demonstrated need.
