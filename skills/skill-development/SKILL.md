---
name: skill-development
description: Develop, revise, evaluate, or maintain reusable Agent Skills. Use when asked to create a skill, turn domain expertise into agent instructions, improve skill activation or behavior, audit a skill collection, or establish skill evaluation and release criteria.
---

# Skill development

Improve agent behavior, not the quantity of instructions. Prefer an existing skill or reference when it already solves the problem.

## Workflow

Choose the depth of work according to the change's risk, scope, and available runtime. A wording correction needs focused checks; a new high-impact or tool-backed workflow needs stronger evidence, realistic execution tests, and failure-path coverage. Honor explicit user instructions and higher-priority runtime policies over skill defaults.

1. Define the capability, intended users, representative tasks, expected outputs, constraints, and non-goals. Inspect existing skills and repository conventions before adding another.
2. Research the domain using [research guidance](references/research.md). Identify decisions and failure modes that general model knowledge or existing tools do not reliably address. Record evidence and its limitations.
3. Establish a baseline before claiming improvement; for minor corrections, targeted regression checks may suffice. Use [evaluation guidance](references/evaluation.md) to define cases, assertions, and comparable conditions. If the runtime is unavailable, mark evaluation as pending.
4. Author the smallest coherent skill. When writing or revising a description, SKILL.md, reference or agent instruction file, read [writing guidance](references/writing.md). Keep the activation description specific and distinguish adjacent tasks. Use progressive disclosure: keep essential decision rules in SKILL.md and load focused references only as needed. Add scripts only when reproducibility or deterministic checks justify them. Make a skill user-invoked with Claude Code's `disable-model-invocation: true` only when the user should start it deliberately, such as a workflow with side effects or a multi-turn session; guidance the agent should apply on its own stays model-invoked. A user-invoked skill's description stays out of model context, so it never activates unprompted; other hosts may ignore or reject the field, so verify the target host before relying on it.
5. When behavior changes materially, evaluate activation separately from task execution. Compare baseline and candidate under matched conditions; inspect failures and regressions before revising. Preserve held-out cases when optimizing against multiple cases.
6. Refactor duplicated, generic, conflicting, or untested instructions. Split skills only where tasks have distinct activation boundaries or independent workflows.
7. Validate against the [Agent Skills specification](https://agentskills.io/specification). Verify relative paths, dependencies, executable scripts, and reproducibility as applicable. Keep the repository's existing standards authoritative; do not silently migrate or overwrite them.
8. Release changes through the repository's normal review process. Report actual checks, unresolved issues, assumptions and live evaluation status separately.

## Release evidence

Record the skill purpose, trigger boundary, material sources, checks actually run, results, remaining limitations, and maintenance triggers. For behavioral comparisons also record baseline and candidate versions, cases, rubric, and regressions. Never represent a proposed test or structural check as a successful agent evaluation.

A low-risk initial skill may be reviewed and merged with behavioral evaluation explicitly pending if static checks pass and the reviewer accepts that limitation. Require appropriate behavioral and safety checks before endorsing high-impact or irreversible workflows for operational use. Follow repository review conventions; avoid unrequested merges or changes to default branches.
