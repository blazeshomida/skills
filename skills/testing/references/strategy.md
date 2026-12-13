# Test design

## Select evidence by risk

| Method | Useful evidence | Limit |
| --- | --- | --- |
| Focused unit or component | Deterministic rules, boundaries, state transitions | Does not establish real dependency compatibility. |
| Integration or contract | Serialization, database, process, network and package boundaries | A simulated dependency can diverge from reality. |
| End-to-end or consumer scenario | Supported user journey through assembled system | Slower, less precise fault localization; choose important journeys. |
| Characterization | Current observable legacy behavior before change | Observed behavior is not necessarily correct or supported. |
| Property-based | Invariants across generated inputs and sequences | Properties and generators can be incomplete or incorrect. |
| Fuzz and fault injection | Malformed inputs, unexpected paths and failure containment | Does not replace assertions for domain correctness. |
| Compile/type/diagnostic test | Accepted and rejected usage, public type contract | Does not establish runtime validity. |

Choose the mix based on cost, feedback speed and risk, not a fixed test pyramid ratio. Test public or meaningful internal contracts; check implementation details only when they are consequential requirements, such as avoiding a network request. Use real dependencies in safe isolated environments where needed. Prefer deterministic stubs or fakes for narrow scenarios, and verify important assumptions against the real boundary. Mock interactions only when the interaction itself is the contract.

## Construct useful cases

- Derive expected results from a specification, independently calculated example, reference implementation or explicit invariant. Do not reproduce the implementation algorithm as the only oracle.
- Test accepted and rejected inputs, thresholds on both sides, empty/missing data, zeros, duplicates, overflow, units, ordering, time zones, state transitions, concurrency and partial failures where relevant.
- Name cases by observable behavior and conditions; keep setup readable and isolate shared state. Control clocks, random seeds, filesystem paths and external services. Prefer small representative fixtures without secrets or customer data.
- For numeric results, choose justified tolerances and units; compare exact values when appropriate. For nondeterministic systems, use explicit statistical or invariant-based criteria rather than pretending every sample must be identical.
- Use properties such as conservation, monotonicity, idempotency or independent cross-checks only where the domain guarantees them. A mutually incorrect encoder and decoder can pass a round-trip property.
- For generated cases, retain reproducible counterexamples and boundary examples. For snapshots, review meaningful differences before acceptance. Do not auto-bless output from a potentially incorrect implementation.
- Exercise actual developer-facing calls, examples and recovery paths; compare user task success separately from correctness tests.

## Research basis

Accessed December 12, 2026. These are practical adaptations, not mandatory test counts or frameworks.

| Source | Supports / limitation |
| --- | --- |
| [Fowler, Test Driven Development](https://martinfowler.com/bliki/TestDrivenDevelopment.html) | Beck's iterative test-first workflow and test case sequencing, as described by Fowler; not a claim that all changes require TDD. |
| [Ham Vocke, The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) | Complementary scopes and feedback costs; example uses services, not a universal ratio. |
| [Fowler, Test Double](https://martinfowler.com/bliki/TestDouble.html) | Meszaros's distinction between kinds of substitutes; choose by the evidence needed. |
| [Feathers, legacy code interview](https://www.infoq.com/podcasts/working-effectively-legacy-code/) | Characterization and seams; author's interview, not full book. |
| [Hypothesis documentation](https://hypothesis.readthedocs.io/en/latest/) | Generated inputs, failure replay and stateful testing; framework-specific features illustrate general methods. |
| [SQLite testing](https://sqlite.org/testing.html) | Boundary, malformed data, crash, resource failure and compound failure testing in a mature database; adapt scope to actual risk. |
| [Rust compiler UI tests](https://rustc-dev-guide.rust-lang.org/tests/ui.html) | Expected diagnostics and rejected programs can be tested; compile failure alone is not a sufficient oracle. |
| [Google, Test Behavior, Not Implementation](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html) | Reduce fragile coupling between tests and implementation; observable implementation requirements are exceptions. |
