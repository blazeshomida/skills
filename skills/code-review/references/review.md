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

## Standards and spec

Keep these axes apart: a change can follow every standard and build the wrong thing, or do exactly what was asked while breaking conventions.

- **Standards:** for each violation, cite the documented rule and its file. Gather every file that says how code is written, including `CONTRIBUTING.md` or a coding-standards file, and skip what tooling already enforces.
- **Spec:** for each finding, quote the spec line: requirements missing or partial, behavior nobody asked for, and requirements that look implemented but behave wrongly. If no spec exists, say so and skip the axis.

When sub-agents are available, give each axis a fresh context with the diff, the commit list and its own sources, and report both side by side.

Optionally, the standards axis can also flag these smells. Label each as a judgement call ("possible feature envy"), never a hard violation; a documented repo standard overrides any of them.

| Smell | Sign in the diff | Usual fix |
| --- | --- | --- |
| Mysterious name | A name doesn't say what it does or holds | Rename it; if no honest name comes, revisit the design |
| Duplicated code | The same logic shape in more than one hunk | Extract the shared shape |
| Feature envy | A function uses another object's data more than its own | Move it to that data |
| Data clump | The same fields or parameters travel together | Bundle them into a type |
| Primitive obsession | A string or number stands in for a domain concept | Give the concept a small type |
| Repeated switch | The same branching on one type recurs | Share one map or use polymorphism |
| Shotgun surgery | One logical change touches many scattered files | Gather what changes together |
| Divergent change | One module edited for unrelated reasons | Split it by reason to change |
| Speculative generality | Hooks or parameters the spec doesn't need | Inline until a need appears |
| Message chain | Callers walk `a.b().c().d()` | Hide the walk behind one method |
| Middle man | A module that mostly delegates | Call the target directly |
| Refused bequest | An implementer ignores most of what it inherits | Prefer composition |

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
- [Matt Pocock, code-review skill](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/code-review) (MIT, commit 6634aff, accessed December 21, 2026; [upstream license](../LICENSE-mattpocock-skills.txt)): adapted for the separate standards and spec axes and the smell baseline, which draws on Martin Fowler's *Refactoring*, chapter 3. Spec sources and severity reporting follow this collection's rules.

Severity labels, exact-revision reporting and workstream batching are project conventions derived from the user's requirements and existing migration decisions, not claims of a universally standardized review taxonomy.
