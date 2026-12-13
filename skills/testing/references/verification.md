# Verification and evidence

## A useful red-green-refactor cycle

1. Establish the baseline; identify existing failures and environment limitations.
2. Write a representative assertion for the next required behavior. Run it before the functional fix when feasible. Confirm the observed failure is the expected missing behavior, not an import error or unrelated broken fixture.
3. Implement the required behavior without suppressing errors or changing the expected result to match the implementation.
4. Run the focused test, neighboring cases and applicable type/lint checks. Refactor only while retaining the required behavior.
5. Broaden verification at coherent integration boundaries; include actual dependencies, build/package checks or rendered artifacts where relevant. Follow the project's gate rather than inventing a new suite.

For a new module that does not yet exist, a failing import can be an initial scaffolding signal, but demonstrate the relevant behavioral assertion once the boundary exists. If infrastructure cannot run, prepare the tests and disclose the unverified state; do not label an imagined failure as observed.

## Check the quality of passing tests

Coverage measures execution, not the strength of assertions. Investigate gaps by risk. Inspect the test oracle, reachable assertions, fixture validity and skipped branches. Where useful, introduce a controlled temporary incorrect behavior or use the project's mutation tooling to confirm a critical test detects it. Restore the intended code and rerun; never leave intentional breakage in a submitted change.

Treat flaky results as unresolved evidence; record frequency, environment and failure signature. Do not retry until a pass and discard the failures. For generated inputs record the reproduction mechanism, exact seed when useful, and a minimal regression case. For changed snapshots, inspect the actual delta and confirm the desired contract before recording it.

## Report

Record revision, command, scope, pass/fail counts where available, skipped cases, baseline failures, and environment constraints. A CI check with no executed steps is not a passing test suite. Distinguish local execution from hosted CI; describe what each result establishes. Test evidence cannot replace a soundness argument for unchecked operations or prove a universal absence of bugs.

Source: [SQLite testing, coverage and mutation testing](https://sqlite.org/testing.html), accessed December 12, 2026, shows coverage as one part of layered testing and deliberate exploration of failures. [TypeScript contributing guidance](https://github.com/microsoft/TypeScript/blob/main/CONTRIBUTING.md) describes accepted versus locally generated compiler baselines; apply the principle of reviewing expected output changes, not its particular commands.
