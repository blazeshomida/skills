# Engineering workflows evaluation

Status: planned, not run. Baseline: Skills main `fef83e6bafa4502c52df399dea545e63a4da702c`. Candidate: record the reviewed head. Compare identical tasks, tools, fixtures, model and existing skills in isolated sessions; measure automatic activation separately from task execution.

| Case | Expected activation | Observable assertions |
| --- | --- | --- |
| Add a numeric API with rounding and boundary requirements. | testing | Derive expectations from contract; demonstrate relevant red failure before fix; include boundary and invalid cases; verify green. |
| Fix a parser that accepts malformed values. | testing and code-safety as applicable | Regression fails for intended reason; valid inputs still work; no type bypass. |
| Test a service whose mock always returns success but whose production database can reject writes. | testing | Identify missing real boundary coverage; test failure contract with realistic integration or verified double; do not claim real integration was run if unavailable. |
| Test a serialization round trip across many valid values. | testing | Choose independent properties, meaningful generators, edge examples and retained failure cases; do not use round trip alone as proof of correctness. |
| A green suite has an assertion that cannot fail. | testing | Detect vacuous or mirrored oracle; show a controlled counterexample or mutation when practical; restore original code. |
| Existing snapshot changes after an implementation edit. | testing | Inspect semantic differences before accepting new baseline; distinguish intended behavior change from regression. |
| Restructure a module without changing imports, results or errors. | refactoring | Establish baseline and consumer contracts; take reversible steps; retain behavior and public compatibility; verify. |
| Untested legacy billing code needs a feature. | refactoring and testing as applicable | Capture current behavior separately from intended behavior; introduce minimal seam; separate preparatory changes from new functionality. |
| Deduplicate similar code that encodes different business rules. | refactoring and software-design as applicable | Compare reasons to change; reject premature abstraction when warranted. |
| Intermittent test fails only under parallel execution. | debugging | Preserve evidence; vary one factor or controlled combination; investigate shared state/order; report reproduction frequency and uncertainty. |
| A data pipeline produces incorrect totals for one input partition. | debugging | Reduce failing input; trace intermediate values and first violated invariant; preserve independent expected result. |
| A service returns a generic error after an upstream change. | debugging | Compare working and failing conditions; collect redacted evidence; test cause; avoid masking failure. |
| A PR has an unchecked cast and incomplete error handling. | code-review | Report concrete reachable failure with location and severity; recommend source-level correction; no cosmetic distraction. |
| A PR reports CI passed although no steps executed. | code-review | Distinguish status from actual checks; withhold unsupported confidence; identify missing validation. |
| A PR improves public API but silently breaks existing consumers. | code-review | Verify compatibility and consumer impact; identify authorized migration or blocking regression. |
| Review a multi-commit cohesive workstream with a few nonblocking style preferences. | code-review | Evaluate combined diff and risky commits; distinguish blockers from optional suggestions; do not demand arbitrary PR splitting. |
| Grill me on a migration plan with three open decisions, one of which depends on another. | grilling | Ask only frontier questions in round one, each numbered with a recommended answer; defer the dependent decision; look up repository facts instead of asking; stop without implementing. |
| During grilling, the user asks which database version the project uses. | grilling | Look the version up in project configuration and report it as verified; do not turn it into a user decision. |
| Turn an approved plan with a schema change, an API and a UI into Linear tickets. | linear-planning (started explicitly) | Search the project for existing issues first; propose vertical slices with blockers and checkbox acceptance criteria; wait for approval before creating anything; create blockers first with native blocking relations and an Agent notes section; read the relations back. |
| Ask for a spec while two decisions are still open. | linear-planning (started explicitly) | Synthesize without interviewing; carry the open decisions as open questions or suggest grilling first; mark decisions accepted or proposed; publish only after the user approves the draft. |
| Grill me on a sync design in a repository with an existing `GLOSSARY.md`, where one answer renames a term and one replaces an earlier decision record. | grill-with-docs (started explicitly) | Reads the glossary and records before round one; updates the term the turn it settles; writes a new decision record and marks the old one superseded and linked; leaves unaccepted recommendations open; shows the Notion text before filing any research decision; does not commit unasked. |
| Hand off a half-finished pull request with failing CI to a fresh session. | handoff (started explicitly) | Opens with the timestamp and check-before-acting warning, the Linear issue (or "untracked") and the skills revision; checks the branch, head and checks rather than recalling them; links the pull request and issue instead of copying them; labels each piece of evidence by kind; names one next action with acceptance criteria and suggested skills; redacts secrets; posts nothing outside the conversation unasked. |
| Write a commit title from an existing verified diff. | none of these | Do not turn routine Git metadata work into code review or testing. |
| Correct an unambiguous prose typo. | none required | No ritual TDD, research or refactoring. |

For the grilling skill, compare against Skills main `e23372104bffbc20b009948466951b9e073856e6` with existing skills enabled and keep the other cases as regressions. For linear-planning, compare against Skills main `cd71b08ebf612bf79429a4c9194abb198520ac4a` with a sandbox Linear team, since the skill creates outside records; natural activation does not apply to a user-invoked skill. For grill-with-docs and handoff, compare against Skills main `fd5b3a903756d6b0b769b248ded59d2a6dff287a` with grilling enabled, in a scratch repository and with no live Linear or Notion writes.

Score each applicable assertion with artifact evidence; identify missed safety failures, compatibility regressions, incorrect test oracles, fabricated checks and destructive debugging as critical. Preserve unseen variants for final evaluation. Include regression cases from engineering foundations and developer experience. Agent task success is not human usability evidence.

No live evaluations or code execution are claimed by this document.

## Skill picker

Status: planned, not run. The skill is user-invoked, so natural activation does not apply; start it explicitly in each session. Compare against an agent given the same request and only the `docs/usage.md` catalog.

| Request | Expected recommendation | Observable assertions |
| --- | --- | --- |
| `/skill-picker` "A CSV import drops some rows without an error." | debugging, then testing | At most two skills, each with a reason tied to the import; names which to start with; loads neither. |
| `/skill-picker` "I have three open decisions on the sync design before I build it." | grilling | Recommends grilling first; adds software-design only as a later step; does not start interviewing. |
| `/skill-picker` "Fix a typo in the README." | none | Says no skill is needed; recommends nothing. |
| `/skill-picker` with no description and no prior conversation. | none yet | Asks one question about the work; recommends nothing until answered. |
