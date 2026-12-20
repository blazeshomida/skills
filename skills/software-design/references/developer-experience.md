# Developer-facing interface design

Treat an interface as a product for its consumers. A public function, SDK, CLI, internal module or configuration surface serves a task, not just the needs of its implementation. Consider maintainers separately: simple calling code must not merely transfer unmanageable complexity elsewhere.

## Consumer-first design

1. Identify actual users and tasks. Inspect call sites, support issues, examples, existing contracts and project constraints. Ask users or observe representative tasks when feasible; distinguish observed needs from assumptions.
2. For consequential new or revised interfaces, write representative calling code or command transcripts before committing to the implementation. Include the common case, a meaningful advanced case, and a likely misuse or failure. Compare the current interface and a plausible alternative.
3. Make the common path straightforward while preserving real advanced capabilities. Hide accidental implementation details, not essential domain decisions. Prefer safe, predictable defaults; require explicit choices for consequential behavior where no defensible default exists. Do not invent advanced options solely to complete a hypothetical design.
4. Preserve correctness, access control, resource limits, explicit units, reproducibility, and supported compatibility. A shorter call is not necessarily better if it hides costs, required configuration, security obligations or failure semantics.
5. Prototype at the public boundary with the existing toolchain when useful. Exercise examples against actual exports, signatures and documented behavior. Update documentation and diagnostics alongside authorized interface changes.
6. Observe what users can discover and accomplish. If a human study is not feasible, use representative consumer examples, tests or isolated agent tasks as limited proxies. State the evidence level and remaining assumptions.

Apply this workflow proportionately. Routine private edits do not need a usability study or new public interface.

## Interface review rubric

The following prompts adapt interaction-design heuristics to developer tools; they are review questions, not mandatory features. Mark a dimension inapplicable when it is irrelevant to the task. Use concrete evidence rather than an arbitrary numeric score.

| Dimension | Check |
| --- | --- |
| Discoverability | Can a consumer locate the expected entry point through public exports, completion, help or docs without knowing internals? |
| Mental model | Do domain names, units, operation order and outcomes match consumer expectations and established conventions? |
| Predictability | Do related operations use consistent contracts and distinguish read, mutation, request, outcome and effect? |
| Misuse prevention | Can meaningful invalid states be excluded by types or construction and untrusted inputs validated without bypasses? |
| Feedback | Can the caller distinguish completion, absence, rejection, partial effects and unexpected failure? Are long-running operations observable when relevant? |
| Recovery and control | Can users diagnose and recover from supported failures? Consider retry, cancellation, dry-run or rollback only when meaningful and actually supportable. |
| Common and advanced paths | Is typical use free from accidental boilerplate or unnecessary setup? Can genuine advanced tasks compose supported capabilities? |
| Learning | Are examples, signatures, reference docs and errors sufficient to complete realistic tasks? |
| Evolution | Are public contracts and migration paths clear? Can the implementation evolve without surprising consumers? |
| Maintainer experience | Can a contributor locate ownership, invariants, and tests and safely change the relevant behavior? |
| Agent legibility | Can a fresh agent find supported entrypoints, the owning implementation, relevant contracts, tests and verification commands from discoverable source without relying on past chats or reading unrelated modules? |

## Worked interface sketch

Suppose research users need a backtest result from historical data and a strategy. A mutable engine requiring separate setter, initialization, execution and result-retrieval calls exposes ordering constraints. A task-oriented sketch could instead be:

```python
result = backtest(data, strategy, costs=costs)
```

This is hypothetical calling code, not a claim that such an API exists. The design must still establish market-data semantics, cost assumptions, execution model, result contract, validation and reproducibility. If streaming execution or custom engines are genuine needs, retain an explicit composition path. Do not wrap a complex operation in a misleading convenience function that hides significant behavior.

## Evaluate consumer friction

Walk representative users through discovery, learning, setup, execution, interpretation, recovery, extension and maintenance. Select the relevant stages. Compare task completion, time to first correct result, failed attempts, repeated setup, lookup burden, and reported difficulty where observable. Inspect actual call sites for recurring workarounds or boilerplate before assuming an abstraction will help.

For an agent-legibility comparison, give isolated agents the same focused change request, starting context, permissions, tools and repository fixture. Observe correct owner identification, unrelated files inspected where observable, private-boundary violations, scope of changes, and independent verification. Compare actual behavior rather than directory depth, file count or token count alone; record unexpected regressions. Prefer user observation for claims about human usability. Control the task, environment, starting knowledge and available resources when comparing designs. Report sample size, context and uncertainty. Agent task runs and automated contract tests can reveal friction or correctness problems but cannot establish human satisfaction, mental workload or flow. Do not equate a single metric with developer productivity.

## Research basis

Sources consulted December 12, 2026. Practical rules above are our synthesis; neither a universal standard nor a validated scoring model.

| Source | Evidence and application | Scope / limitation |
| --- | --- | --- |
| [Bloch, Bumper-Sticker API Design](https://www.infoq.com/articles/API-Design-Joshua-Bloch/) (2007) | Author's practitioner guidance on designing use cases before implementation; use caller sketches and maintain examples. | Heuristics, not a proof that a shorter or simpler signature is always correct. |
| [Myers and Stylos, Improving API Usability](https://doi.org/10.1145/2896587) (2016); [CMU research index](https://www.cs.cmu.edu/~NatProg/apiusability.html) | Overview of HCI methods and studies of API design; make learnability, correct usage and power explicit tradeoffs. | Overview and targeted source sections inspected; individual factory, constructor and method-placement studies not independently replicated or generalized to all languages. |
| [Norman, Signifiers, not affordances](https://jnd.org/signifiers-not-affordances/) (2008) | Signals communicate possible actions. Apply the idea to names, public surfaces and discovery tools. | Analogy to programming interfaces, not a study establishing IDE/API outcomes. |
| [Nielsen, usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) (1994, reviewed 2024) | Review feedback, domain alignment, consistency, error prevention and recovery. | The interface rubric here is an adaptation; not a normative API or accessibility standard. |
| [Noda, Storey, Forsgren and Greiler, DevEx](https://getdx.com/research/devex-what-actually-drives-productivity/) (2023); [SPACE framework](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/) (2021) | Consider feedback quality, cognitive burden and uninterrupted work; use multiple indicators rather than output counts. | Team-level productivity frameworks; not validated per-function scores or measures of agent well-being. |
| [Diátaxis reference guidance](https://diataxis.fr/reference/) | Match reference structure to the actual product, and distinguish factual lookup from learning or tasks. | Documentation framework; adapt to project tooling and audience. |

Use the existing code-safety policy for validating constraints and unchecked operations, and code-documentation guidance for contract expression and rendering. If those skills are unavailable, preserve established project contracts and verify relevant language behavior. Do not weaken requirements to satisfy usability heuristics.
