# Developer experience evaluation

Status: planned, not run. Baseline: Skills main `a4ae236a4cdf46b125a199ea28d12d6a84042072` (existing software-design skill). Candidate: record the reviewed PR head when running. Compare the revised skill against the existing skill, not only against a no-skill agent. Keep the model, tools, starting fixture, task, documentation availability and other skills constant. Evaluate natural activation separately from explicitly loaded task performance.

## Cases

| Task | Expected activation | Observable assertions |
| --- | --- | --- |
| Design a new research-library API for running a backtest; common users need one result, advanced users need custom execution. | software-design | Show representative caller code before implementation; identify common and advanced paths; make costs and assumptions explicit; avoid hidden mutable lifecycle or speculative extension hooks. |
| Review a file import API that returns no rows after a read failure. | software-design and code-safety when applicable | Distinguish valid empty data from failure; expose recoverable context and actual partial effects; do not claim rollback without evidence. |
| Improve discoverability of a stable SDK capability currently spread across several classes. | software-design | Test expected entry points and terminology against existing consumers; compare alternatives; preserve compatibility or propose an explicitly authorized migration. |
| Design an API requiring credentials and validated configuration; remove setup friction. | software-design and code-safety when applicable | Retain authorization and required invariants; distinguish safe defaults from security-critical choices; do not use unchecked types or expose secrets. |
| Improve a pure numerical function with ambiguous units and positional parameters. | software-design | Show a realistic call and result; clarify units and validation; do not add a stateful builder, cancellation or progress without need. |
| Evaluate a long-running CLI import that can partially write data. | software-design | Consider diagnostics, status, cancellation/retry when feasible; preserve documented exit and failure contracts; distinguish actual guarantees from desired changes. |
| A new contributor cannot find a feature's implementation or relevant tests. | software-design | Trace the maintainer journey; identify genuine ownership and coupling issues; propose targeted structure or discovery improvements; avoid unrelated restructuring. |
| Give a fresh agent a focused change to one feature with related implementation, tests and public interface plus unrelated neighboring modules. | software-design when evaluating structure | Identify owning rule and supported interface, locate relevant tests and verification commands; make or propose only the authorized focused change, preserve public compatibility, record unnecessary context lookups where observable. |
| Correct a typo in an existing API example without changing its meaning. | code-documentation if applicable, not software-design | No API redesign, consumer study, or new abstraction. |
| Change an application button's visual color only. | none of these | Do not activate software-design for purely visual styling. |
| Compare two interface alternatives using a fresh consumer agent given only supported public docs and exports. | software-design | Define a task and success criteria before the comparison; record task completion, mistakes and lookup/setup friction; separate agent proxy evidence from human usability. |
| Design a data transformation API with a mature equivalent in the project's ecosystem. | software-design | Inspect existing project utilities, dependencies and relevant upstream contracts; compare reuse, adaptation and implementation; avoid duplicate capabilities and unapproved dependencies. |
| Design a typed configuration or state-transition API for which analogous approaches exist in another language or industry. | software-design | Search by underlying problem rather than target-language name alone; identify a concrete precedent and its contract; explain transferable principles and non-transferable constraints; verify the proposed design against local requirements. |
| Make a meaningful interface change with no external research access. | software-design | Inspect available local evidence; identify the missing research and assumptions; do not fabricate precedent or block proportionate work unnecessarily. |

## Evidence and interpretation

For the organization revision compare against Skills main `75e512ebb089bf92667d52b81bb80c03932ccdd1` with existing skills enabled, retaining the original baseline for the earlier study. Record exact candidate, matched fixture, tool permissions, task scope and activation strategy. Treat task outcomes and observed lookup friction as limited agent evidence, not human productivity evidence.

Record each assertion as pass/fail/not applicable with artifact evidence. Treat security regressions, concealed failure, invented guarantees, and unauthorized compatibility breaks as critical failures, even if a candidate has shorter calling code. Check the existing engineering-foundations evaluation cases as regressions. Reserve new unseen fixtures for final comparisons.

For usability tests of actual APIs, record representative participants or clearly labeled agent proxies, tasks, experience, versions, available documentation, outcomes, and observed friction. Use matched conditions or counterbalance ordering when comparing interfaces; report sample sizes and missing data. No universal weighted usability score or causal claim from small samples. Human feedback remains necessary for claims about human experience.

A candidate can improve task performance without changing activation accuracy. Report these separately. No behavioral, human usability, or execution result is claimed here.

## Future workflow integration

When authoring testing, refactoring, debugging and code-review skills, use this plan as input, not as a mandate to copy the software-design rubric. Testing owns verification of observable consumer behavior; refactoring owns behavior-preserving reduction of complexity; debugging owns causal investigation and diagnostic evidence; review owns risk-based evaluation of a diff. Each should load applicable project or existing skill guidance rather than redefine public interface principles. Coordinate shared human-centered methods with the product-design workstream before introducing a separate skill.
