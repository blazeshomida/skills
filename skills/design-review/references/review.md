# Design review methods

## Choose the evidence

| Evidence | Supports | Does not establish alone |
| --- | --- | --- |
| Brief and static screenshot | Visual hierarchy, visible content, alignment and obvious clipping | Working keyboard, state transitions or accessible semantics. |
| Rendered browser/device inspection | Actual layout and exercised interaction states | User comprehension across audiences or complete conformance. |
| Heuristic inspection | Plausible usability problems grounded in known principles | Observed frequency or actual user research. |
| Moderated task testing | Observed task success, friction and recovery among participants | Universal usability or statistical prevalence without suitable study design. |
| Criterion-based accessibility testing | Specific applicable requirements and measured failures | Whole-product conformance from a partial sample. |

Inspect navigation, labels, next action, status, prevention and recovery; visual hierarchy, density, alignment and token consistency; focus, touch, keyboard, motion and state; actual data semantics, scales and units. Compare reference fidelity only where a reference is actually the intended target. Do not treat every visual difference as a defect. Select checks by risk and platform rather than requiring every lens on a narrow change.

## Prioritize findings

- Blocker: essential task cannot complete, critical access barrier, or consequential unsafe/misleading behavior.
- Major: substantial friction, loss of discoverability, recurring errors or broken meaningful interaction.
- Minor: localized issue with limited effect or straightforward recovery.
- Polish: optional improvement or preference, unless an explicit requirement makes it material.

These labels are a project rubric, not Nielsen's original numeric scale. Consider likely frequency, impact and persistence; distinguish estimates from observed evidence. An issue affecting relatively few people can still be critical when essential access is denied.

For a wizard review, exercise entry, next/previous, validation, dismiss/reopen, submission and recovery. If only a screenshot is available, report visible hierarchy or control ambiguity as such; testable acceptance may specify focus restoration or preserved state, but those remain untested. Do not present the acceptance proposal as a passed test.

Use realistic tasks without steering participants toward the desired solution. Record consent, relevant participant context and actual observations; protect private data. Separate proposed research from completed sessions. Report critical defects first and avoid a composite usability score unless its rubric, weighting and evidence are justified.

## Research basis

[Nielsen's usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) support heuristic inspection; [severity ratings](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/) support considering frequency, impact and persistence. [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) supports realistic research tasks and observation. [W3C evaluating accessibility](https://www.w3.org/WAI/test-evaluate/) supports combining appropriate evaluation methods. Steve Krug's *Rocket Surgery Made Easy* remains practitioner further reading; the earlier draft consulted the author overview, not the full book. Relevant public sources rechecked December 13, 2026.
