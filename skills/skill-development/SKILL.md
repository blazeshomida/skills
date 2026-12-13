---
name: skill-development
description: Develop, revise, evaluate, or maintain reusable Agent Skills. Use when asked to create a skill, turn domain expertise into agent instructions, improve skill activation or behavior, audit a skill collection, or establish skill evaluation and release criteria.
---

# Skill development

Improve agent behavior, not the quantity of instructions. Prefer an existing skill or reference when it already solves the problem.

## Workflow

1. Define the capability, intended users, representative tasks, expected outputs, constraints, and non-goals. Inspect existing skills and repository conventions before adding another.
2. Research the domain using [research guidance](references/research.md). Identify decisions and failure modes that general model knowledge or existing tools do not reliably address. Record evidence and its limitations.
3. Establish a baseline before claiming improvement. Use [evaluation guidance](references/evaluation.md) to define cases, assertions, and comparable conditions. If the runtime is unavailable, mark evaluation as pending.
4. Author the smallest coherent skill. Keep the activation description specific and distinguish adjacent tasks. Use progressive disclosure: keep essential decision rules in SKILL.md and load focused references only as needed. Add scripts only when reproducibility or deterministic checks justify them.
5. Evaluate activation separately from task execution. Compare baseline and candidate under matched conditions; inspect failures and regressions before revising. Preserve held-out cases for the final comparison.
6. Refactor duplicated, generic, conflicting, or untested instructions. Split skills only where tasks have distinct activation boundaries or independent workflows.
7. Validate against the [Agent Skills specification](https://agentskills.io/specification). Verify relative paths, dependencies, executable scripts, and reproducibility as applicable. Keep the repository's existing standards authoritative; do not silently migrate or overwrite them.
8. Release changes through the repository's normal review process. Report actual checks, unresolved issues, assumptions and live evaluation status separately.

## Release evidence

Record the skill purpose and trigger boundary, sources and claims, baseline and candidate versions, cases and rubric, observed results, regressions, remaining limitations, and next maintenance triggers. Never represent a proposed test or structural check as a successful agent evaluation.

Use a draft PR when live evaluation is still outstanding. Avoid unrequested merges or changes to default branches.
