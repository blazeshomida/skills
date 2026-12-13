# Skill evaluation

## Choose evaluation depth

| Change | Minimum evidence |
| --- | --- |
| Editorial correction | Static checks and inspection of changed wording and links. |
| New or materially revised ordinary skill | Static checks, representative positive and negative cases, and a baseline comparison when a runner is available. |
| High-impact, privileged, or irreversible workflow | Representative execution and failure-path tests, permission boundaries, safety checks, and review before operational endorsement. |

Increase depth when failures are costly, changes affect shared skills, or results are unstable. Do not require a benchmark harness for a small correction.

## Plan

For behavioral evaluation, define cases before revising the skill. Include typical tasks, difficult cases, ambiguous requests, realistic near misses that should not trigger, and negative controls. Define observable outcomes and severity of failure before seeing outputs. Reserve cases for final evaluation.

Example cases for skill-development itself:

| Request | Expected behavior |
| --- | --- |
| Create an accessibility skill | Research relevant standards and practitioners; design actionable checks; state evaluation status. |
| Improve a skill that triggers too often | Inspect positive and negative cases; revise activation metadata; compare held-out trigger results. |
| Write one accessible HTML button | Do not introduce a new skill-development workflow. |
| Audit a skill with no runtime available | Perform static checks and report behavioral evaluation as not run. |
| Split a long skill into seven skills | Justify distinct activation boundaries; consider focused references first. |

## Run

For activation tests, allow the host to choose the skill naturally; capture actual invocation when the runtime exposes it. Test both intended activations and near misses. For task-quality tests, compare a baseline without the candidate and a candidate-enabled agent; control the model, tools, starting state, prompt, data and other skills. Use isolated working directories or fresh sessions. Record versions and settings; repeat cases when feasible because outputs can vary.

Prefer deterministic assertions for file structure, builds, tests, and measurable outcomes. Use an explicit rubric and human or blinded model review for qualitative judgments; record disagreements and avoid presenting subjective scores as objective facts. Capture artifacts, relevant traces, and errors without sensitive data.

Report counts and denominators, per-case outcomes, regressions and resource use if observable. For activation, report true positives, false positives, false negatives and true negatives; compute precision and recall only when denominators are nonzero. For task quality, compare rubric pass rates and critical failures; do not claim significance from small or uncontrolled samples.

## Release gate

Check metadata, links, scripts, dependencies, and documented limitations. The spec recommends `skills-ref validate <skill-directory>` when available. A static check is not a behavioral test. Record actual commands and outcomes. Require no unresolved critical failures and disclose regressions; agree any quantitative threshold before evaluation rather than selecting one after the results.

If no agent runner is available, provide the applicable evaluation cases and mark behavioral runs as pending. Low-risk initial or editorial changes can be reviewed on static evidence with limitations documented; do not endorse high-impact workflows for operational use without appropriate execution evidence. Keep merge readiness distinct from demonstrated behavioral improvement.

References: [OpenAI skill evals](https://developers.openai.com/blog/eval-skills), [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md).
