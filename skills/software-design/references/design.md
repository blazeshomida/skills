# Architecture and abstraction decisions

## Decide by change, not file count

- Identify knowledge that might change independently: persistence format, business rules, vendor protocol, presentation, scheduling. Hide that knowledge behind an interface when it reduces caller obligations. A thin adapter can still be useful for isolation, so do not use module size as a metric.
- Group code that serves one capability and tends to change together. A feature may contain its own views, tests and types, but shared infrastructure with genuine independent ownership may remain separate. Avoid broad horizontal dumping grounds.
- Draw a small dependency map for important changes. Identify cycles, internal imports, shared mutable state and duplicated rules. Moving related files together increases locality but does not itself remove coupling.
- Test an abstraction against real callers. Do they share behavior and reasons to change, or only surface syntax? Keep similar code separate when policies diverge. Extract when it hides knowledge, stabilizes a concept, or removes meaningful maintenance cost.
- Prefer direct composition and narrow interfaces to speculative extension hooks. Introduce indirection when a current testability, compatibility, or change requirement warrants it. Measure consequential performance rather than assuming architectural superiority.
- Treat public exports as commitments. Examine import sites and package export maps; do not accidentally expose private internals through barrels. Maintain authorized backward compatibility and verify representative consumers.
- Separate structural refactoring from behavior changes when practical; test existing behavior before and after.

## Worked scenario

Two import features both normalize a timestamp. One interprets exchange-local time; another interprets UTC supplied by a vendor. Similar code is not enough to establish a common policy. Define each boundary contract first. Extract a truly shared conversion operation only if inputs, failure conditions and meaning agree.

## Research and provenance

Accessed December 12, 2026. Sources are scoped evidence, not universal architecture mandates.

| Source | Supports / practical use | Limit |
| --- | --- | --- |
| [Ousterhout, Stanford CS190](https://web.stanford.edu/~ouster/cs190-winter23/) | Information hiding, deep interfaces, iterative review; compare the complexity callers must know. | Course overview, not a full reading of the book; depth is a design heuristic. |
| [Parnas, module decomposition (1972)](https://experts.mcmaster.ca/scholarly-works/2169027) | Decomposition criteria matter; isolate changeable decisions rather than mechanically grouping by execution order. | Publication abstract and bibliographic entry inspected, not the full paper. |
| [TkDodo, The Vertical Codebase](https://tkdodo.eu/blog/the-vertical-codebase) | Colocation and cohesion; distinguish colocation from reduced coupling. | Practitioner guidance in application code, not a universal directory rule. |
| [Beck, Coupling and Cohesion](https://newsletter.kentbeck.com/p/coupling-and-cohesion) | Consider relationships and change costs when organizing code. | Qualitative practitioner framework, not an objective scoring formula. |
| [Fowler, Refactoring](https://martinfowler.com/books/refactoring.html) and [Yagni](https://martinfowler.com/bliki/Yagni.html) | Behavior-preserving changes and avoiding speculative capabilities. | Do not use YAGNI to reject necessary compatibility, safety or current requirements. |

Legacy policy: Naming and shared aspects of JavaScript and Python. Project organization remains a contextual preference; compatibility and real ownership take precedence.
