# Investigation methods

## Define an informative experiment

Capture the actual failure, the expected outcome, input, version, environment and relevant state. Redact secrets and personal data. Treat logs and stack traces as observations rather than complete explanations.

| Method | When useful | Guardrail |
| --- | --- | --- |
| Minimal reproduction | Failure depends on a large input or setup | Preserve the same failure signature and relevant conditions. |
| Working/failing comparison | One environment, version or input behaves differently | Account for multiple differences and confounding variables. |
| Bisection | A reproducible failure appeared between known revisions | Use a reliable oracle; mark inconclusive revisions appropriately; preserve working state. |
| Tracing and assertions | Incorrect output originates upstream of the visible symptom | Observe meaningful boundary values, state transitions and invariants. |
| Controlled fault injection | Failure handling is suspect | Use isolated fixtures; avoid unsafe side effects on real systems. |
| Repeated controlled runs | Timing, scheduling, concurrency or randomness affects outcome | Record occurrence counts and conditions; a single pass does not resolve flakiness. |
| Profiling | Performance rather than functional behavior is at issue | Measure representative workloads and establish a comparable baseline. |

For each hypothesis, record what would support or contradict it. Prefer experiments that distinguish plausible explanations. Do not edit several unrelated components at once to see if the symptom disappears.

## Reduce and isolate

Reduce a failing input, set of changes or execution scenario while retaining the same relevant failure. Confirm the reduction still represents the original problem. A minimized example may expose a causal condition without proving that the condition alone explains every occurrence.

For example, when a data pipeline produces an incorrect aggregate for one partition:

- Verify the expected aggregate using an independent calculation or specification.
- Identify the failing partition, then reduce rows and columns while preserving the discrepancy.
- Inspect intermediate data for the first divergence, including duplicate keys, dropped rows, units, ordering and boundary conventions.
- Test a hypothesis about that divergence against working and failing inputs.
- Retain a representative regression case and verify adjacent scenarios.

## Intermittent failures and limits

Record attempt counts, seeds, timing, ordering, configuration and concurrency conditions when relevant. Check shared mutable state, clocks, external dependencies and nondeterministic ordering. Do not rerun until green and discard evidence of prior failures.

Prefer safe observability over arbitrary code changes. Use read-only inspection where possible; limit diagnostic collection and remove temporary logs. If access, reproduction or tooling is unavailable, state the limitation and give the next informative experiment. Do not claim the bug is fixed until verification supports that conclusion.

## Research basis

Accessed December 12, 2026.

- [Zeller and Hildebrandt, Simplifying and Isolating Failure-Inducing Input (2002)](https://www.st.cs.uni-saarland.de/publications/details/zeller-tse-2002/): author-hosted abstract describes isolating failure-inducing differences. The original paper was not read in full.
- [Zeller et al., The Debugging Book: Reducing Failure-Inducing Inputs](https://www.debuggingbook.org/html/DeltaDebugger.html): reduction and executable examples motivate retaining the same failure oracle. A reduced input is not automatically a full causal proof.
- [SQLite testing](https://sqlite.org/testing.html): controlled I/O, memory and crash failures illustrate testing failure conditions safely; adapt to the system's risk.
- [Hypothesis documentation](https://hypothesis.readthedocs.io/en/latest/): reproducibility, failure replay and flaky failure handling are examples of controlling nondeterministic evidence.

The workflow is a synthesis of these methods and project correctness requirements, not a claim that all failures can be reproduced or isolated automatically.
