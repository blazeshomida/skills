---
name: code-safety
description: Design or review correctness-sensitive code, type-system failures, runtime validation boundaries, unchecked operations, invariants, failure handling, and state transitions. Use when fixing unsafe casts, modeling invalid states, parsing untrusted data, or reviewing failure guarantees; not merely for routine formatting.
---

# Code safety

Make invalid states difficult to represent and unexpected failures visible. Static types are not a substitute for validating untrusted runtime data.

## Requirements

- Never use `as any` or deliberate type-system bypasses to silence an incorrect model. Do not weaken strict checking or add broad suppressions to get a build passing.
- Validate untrusted data before treating it as a trusted domain value. Preserve the distinction between absence, rejection, partial success, and unexpected failure.
- Never conceal an unexpected error by returning misleading success or empty data.
- If an unchecked operation is genuinely necessary, minimize its scope, preserve the conditions that justify it, and document those conditions with a nearby `SAFETY:` comment. A comment is not proof.

## Workflow

1. Identify caller preconditions, trust boundaries, domain constraints, state transitions, resource ownership, and failure effects. Trace values from ingress to use.
2. Fix types at their source; prefer compiler-supported narrowing, validated constructors, discriminated results or state-specific interfaces where useful. Avoid speculative wrapper types.
3. Check external input shape and consequential domain rules (units, ranges, identifiers, consistency). Validate at the appropriate boundary; avoid repeatedly parsing already-validated immutable values.
4. Prefer checked operations. If considering an unchecked alternative, establish an actual need and show why the relevant preconditions hold along all paths, including mutation, concurrency, aliasing, and exceptional exits as applicable.
5. Keep unsafe details behind a safe interface where possible. Use [safety and contracts guidance](references/contracts.md) to review obligations and failures; use [language boundaries](references/languages.md) for language-specific examples.
6. Test representative valid, invalid, edge, and failure cases. Run the project's existing type and lint checks; do not claim a guarantee unsupported by the language or tests.

## Boundaries

Rust memory safety, TypeScript static checking, and Python gradual typing are different systems. Generalize verification principles, not their semantics. Consult language-specific project conventions for exact compiler/linter flags and API syntax. For documentation formatting, use code-documentation or project documentation guidance when available.

Report any unchecked operation, the proof obligation, how it was verified, remaining risk, and unavailable checks. Do not endorse high-impact changes on unverified assumptions.
