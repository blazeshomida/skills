# Skill evaluation pilot

Status: tooling and synthetic regression fixtures, not completed behavioral evaluation. The pilot costs nothing to list, prepare or summarize; actual agent sessions are separately authorized and may consume credits.

## Scope

Keep the existing domain evaluation plans as the coverage backlog (135 planned scenarios across seven documents at the pilot baseline). Convert selected cases into machine-readable suites when their fixtures and grading criteria are sufficiently concrete. Do not mechanically turn conditional activation descriptions or broad review questions into binary expected outcomes.

The standard-library Python tool provides an offline planner and evidence aggregator. It never invokes an agent, executes a case's prompt, runs submitted commands, reads evidence links, installs software, or writes files. It is deliberately not a provider adapter, automated grader, sandbox, or full evaluation framework.

| Evaluation mode | Planned trials per case per repetition |
| --- | --- |
| Natural activation | One candidate session; observe whether the target skill actually loads. |
| Task quality | One baseline and one candidate session with matched conditions. |

Use the same model, host, tool permissions, initial fixture and comparable skill inventory. Record exact revisions and the intended skill difference, including a skill disabled in the baseline when relevant. Revisions may coincide if the enabled skill set differs. For activation, do not explicitly name or load the target; use its actual host trace, not a self-report or guess from output. For task comparisons, define a consistent activation strategy before running; explicit loading is acceptable for testing execution quality, but is not a natural activation test. Run each session in isolation. Send only the job prompt (and agreed common fixture/instructions) to the evaluated agent, not grading expectations or the other arm's output. Prefer independent/blinded assessment when feasible.

## Selective use

From the repository root, list the four pilot cases:

```sh
uv run --locked python scripts/evaluate_skills.py list
```

The following example prepares a single paired task; set the revision variables to the actual 40-character commit IDs and replace the setup descriptions with actual conditions before use. Choose a new local output path that does not overwrite existing evidence.

```sh
uv run --locked python scripts/evaluate_skills.py plan \
  --case task-typescript-boundary \
  --baseline "$BASELINE_SHA" --candidate "$CANDIDATE_SHA" \
  --environment "Actual model, host, permissions, fixture and settings" \
  --baseline-setup "Actual baseline skill inventory and activation strategy" \
  --candidate-setup "Actual candidate skill inventory and activation strategy" \
  > run.json
```

Repeat `--case` to select several IDs or use `--skill code-safety` to select all pilot cases targeting that skill. `--repeats` defaults to one (1–100); each repetition is a new isolated session. The four-case pilot requests six sessions per repetition, not 27 skill-wide benchmarks. Start small and prioritize critical behavior, actual failures and changed skills. If host/provider support or budget is unavailable, keep trials unrun. An optional global `--suite PATH` before the subcommand selects a different JSON suite.

## Version 1 format

The checked-in [pilot suite](../../evaluations/pilot.json) is the concrete case example. Each case has a stable ID, target skill, mode, risk, prompt and either a boolean activation expectation or a list of individually identified assertions with descriptions and critical flags. Case and assertion IDs are lowercase hyphenated identifiers. Define expectations before observing results. Keep separate held-out suites; the checked-in pilot is development data, not held-out evidence.

The generated run JSON includes the canonical suite SHA-256, declared setup/revision information, selection, repetitions, jobs and an empty results array. Retain the generated plan unchanged except for appending result records. Store sanitized evidence and artifacts privately; do not commit real transcripts, secrets, personal data or private datasets. Record the evidence location and relevant observed details for each result. The checker verifies structure and suite consistency, not authenticity, actual revision existence, fixture equivalence or truth of the evidence.

Example activation result (illustration only, not an observed run):

```json
{
  "case_id": "activation-safety",
  "arm": "candidate",
  "repeat": 1,
  "status": "completed",
  "evidence": "Replace with actual host trace reference and observation.",
  "observed": true
}
```

Use `false` only when reliable trace evidence establishes nonactivation; `null` means the host cannot establish activation. For a task result, replace `observed` with a `checks` object keyed by every predefined assertion ID. Each grade contains `status` (`pass`, `fail`, or `not_run`) and a nonempty `evidence` explanation. An ungraded assertion must be explicit; do not drop it. If execution itself was blocked or errored, record `status: "blocked"` or `"error"` and evidence without `observed` or `checks`. Leave unattempted jobs unrecorded. Do not fabricate grades from a proposed implementation; use deterministic checks where practical and independent qualitative judgment where needed. A text-only high-risk review case is not a substitute for permission-boundary execution in disposable environments.

## Report

```sh
uv run --locked python scripts/evaluate_skills.py report run.json
```

The output includes planned/recorded trials, per-trial outcomes, observed candidate activation confusion counts, precision/recall on observed trials only (null for undefined denominator), unknown activation count, matched task comparisons and per-arm counts of trials with failed or unverified critical assertions. Missing, blocked, error and unknown remain distinct. Task pass requires all assertions to pass; any failing assertion yields fail; otherwise an ungraded assertion yields unknown. Only fully classified pass/fail pairs contribute to improved/regressed/tied counts; incomplete pairs are separate. A tied binary outcome does not prove all individual assertions are unchanged: inspect original grades and critical evidence, including newly failing assertions. Mixed outcome counts are inventory, not a composite skill score.

Exit zero means reporting succeeded, not that a skill passed or can be endorsed. The output is descriptive, not a significance test or automatic release gate. Missing observations can bias precision and recall. Report denominators and coverage, independently review critical failures, and agree thresholds before evaluating. Retain the exact run file, suite revision and sanitized artifacts for regression comparisons. Do not infer improvement from different models, unmatched fixtures, or a small uncontrolled sample.

## Research and next steps

[OpenAI skill evaluations](https://developers.openai.com/blog/eval-skills) describes explicit skill checks, isolated projects and recorded outcomes. [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) separates trigger evaluation, execution, grading and benchmark comparison; its runtime-specific scripts are not imported. [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) supports task-specific criteria and human calibration. Consulted December 13, 2026. The format is a local, deliberately smaller adaptation, not compatibility with either provider's schema.

The existing repository unit-test command discovers the offline regression tests. Synthetic fixture passes establish planner/report behavior only. After a real pilot, decide whether a provider adapter, executable fixture library, assertion-level comparison, or additional schema tooling is warranted. No new dependency, CI job or paid agent invocation is required for this increment.
