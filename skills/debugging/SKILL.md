---
name: debugging
description: Investigate software defects, unexpected results, intermittent failures, regressions and performance anomalies. Use for reproducing failures, tracing causal conditions, isolating changes and verifying a diagnosis; not for speculative rewrites or routine test execution without a failure.
metadata:
  adapted-from: "https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/diagnosing-bugs"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock"
---

# Debugging

Treat debugging as an evidence-driven investigation rather than a sequence of guesses.

1. Define the symptom, expected behavior, affected version, environment and impact. Preserve relevant evidence and developer work. For dangerous operations, contain the problem before experimenting.
2. Reproduce the failure in the smallest safe representative environment. Reproduction is done when you can name one command, already run, that goes red on this bug: it asserts the reported symptom, gives the same verdict every run, finishes in seconds and runs unattended. For intermittent failures, raise the reproduction rate until it is debuggable instead of waiting for a clean repro. If no such loop can be built, say what you tried and what access or capture would allow one. Use [investigation methods](references/investigation.md) to build and tighten the loop.
3. Trace the relevant execution path and compare working versus failing conditions. Identify the first observed contract violation, not merely the place an exception surfaces.
4. Form hypotheses that make different observable predictions. Choose the lowest-cost informative experiment; change one factor or a controlled combination at a time. Use [investigation methods](references/investigation.md) for reduction, tracing, bisecting and intermittent failures.
5. Verify the causal explanation against the available evidence. If the cause remains uncertain, distinguish confirmed observations from hypotheses. Do not mask errors, silence checks or claim a root cause just because a workaround succeeds.
6. Make a minimal correction within authorized scope, preserve existing supported behavior and add a regression test where practical. Verify the original failure and adjacent valid paths; remove temporary instrumentation.
7. Report symptom, reproduction, evidence, cause or remaining uncertainty, correction, checks and risks. Redact secrets in every shown command and output. Do not describe an unexecuted experiment as a finding.

Use testing for regression evidence, code-safety for correctness obligations, and refactoring for structural changes. Follow local project constraints if those skills are unavailable. Avoid destructive production experiments or unauthorized access to diagnostic data.
