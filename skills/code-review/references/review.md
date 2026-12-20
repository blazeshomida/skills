# Review criteria and findings

## Inspect the change in context

| Area | Review question |
| --- | --- |
| Requirements | Does the change solve the intended task without unrelated behavior changes? |
| Correctness | Can relevant inputs, boundaries, state transitions or errors produce incorrect results? |
| Safety | Are authorization, validation, resource ownership and unchecked obligations preserved? |
| Compatibility | Do existing callers, serialized formats, configuration, migrations and public exports still work as promised? |
| Architecture | Are responsibilities, dependency directions and abstractions appropriate to actual change patterns? Are imports across module boundaries supported, shared rules coherently owned, and focused changes locally discoverable without unrelated restructuring? |
| Consumer experience | Can users discover, understand, use and recover from the interface without accidental complexity? |
| Verification | Do tests assert independent expectations and exercise the relevant real boundaries and failures? |
| Documentation | Do contracts and examples agree with actual behavior and generated output? |
| Operational effects | Are consequential performance, resource, deployment and rollback assumptions supported? |

Use software-design and project conventions when judging module boundaries. Report demonstrable coupling, broken supported imports or ambiguous ownership with evidence; do not treat directory depth, file count or a personal layout preference as a defect by itself.

Scale review effort to risk. Review the entire relevant diff; inspect connected unchanged code rather than treating each changed line in isolation. For a coherent multi-commit workstream, inspect the combined integration outcome and individual commits where their ordering, migration or risk matters. Small commits do not imply separate PRs. Split review scope when independent objectives, risks or release requirements warrant it.

## Findings

Use concrete, actionable findings. Severity depends on actual impact and reachability, not merely the category.

| Classification | Meaning |
| --- | --- |
| Blocking defect | A demonstrated or well-supported violation of a required contract, safety condition or integration gate. |
| Material risk / missing evidence | A consequential unresolved question or verification gap. Explain whether it prevents readiness under the applicable gate. |
| Nonblocking improvement | A useful change that is not necessary for correct integration. |
| Nit / preference | Optional readability or stylistic suggestion, unless it violates explicit project requirements. |

For each material finding, include the location, behavior or contract, conditions that expose the problem, consequence, and focused correction. Cite evidence; distinguish static reasoning from a reproduced failure. Avoid inventing line numbers, repeating the same root cause or treating every hypothetical edge case as a defect.

Example: an importer catches all read errors and returns an empty list. If callers treat an empty list as successful completion, explain which failure is concealed and how it can propagate to incorrect downstream behavior. Recommend preserving absence versus I/O failure and adding a regression case, rather than requesting a broad rewrite.

## Assess evidence and readiness

Review actual check logs and exact revisions when available. A hosted workflow that executed zero test steps does not verify the change; independently verified local checks may provide separate evidence if the project permits them. Report skipped, blocked and pending checks explicitly. Do not label static inspection or planned tests as successful execution.

If no material findings are identified, state the reviewed scope and limitations rather than guaranteeing correctness. Resolve ordinary suggestions without unnecessary review cycles; escalate genuine disagreements about contracts, risks or authority. Approval and merge remain subject to project rules and authorization.

## Research basis

Accessed December 12, 2026.

- [Google Engineering Practices, What to look for](https://google.github.io/eng-practices/review/reviewer/looking-for.html): design, functionality, complexity, tests, naming, comments, documentation and context. Adapt to project risk and applicable review scope.
- [Google, Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html): balance improving code health with developer progress rather than demanding perfection. Not a waiver of required safety or integration gates.
- [Google, Navigating a CL](https://google.github.io/eng-practices/review/reviewer/navigate.html) and [Writing review comments](https://google.github.io/eng-practices/review/reviewer/comments.html): establish context, explain rationale and distinguish required changes from optional advice.
- [Sadowski et al., Modern Code Review: A Case Study at Google (2018)](https://research.google/pubs/modern-code-review-a-case-study-at-google/): research context for review practices; publication page consulted, not a full paper analysis or universal evidence of optimal PR size.

Severity labels, exact-revision reporting and workstream batching are project conventions derived from the user's requirements and existing migration decisions, not claims of a universally standardized review taxonomy.
