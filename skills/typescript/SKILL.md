---
name: typescript
description: Implement or review TypeScript type models, public signatures, narrowing, runtime boundary typing, generics, discriminated unions, inference, declaration exports and compiler correctness settings. Use for substantive TypeScript-specific decisions, not purely JavaScript runtime behavior, visual styling or routine formatting.
---

# TypeScript

Make the model reflect the real domain. Fix incorrect types at their source rather than making individual call sites compile.

1. Inspect the project's TypeScript version, effective compiler configuration, runtime, exports and relevant upstream types. Preserve `strict` checking and applicable project exceptions.
2. Use explicit, readable public signatures and named domain shapes; infer simple locals. Prefer interfaces for object contracts and type aliases for unions, functions, primitives, tuples and type computations as project defaults, not language requirements.
3. Start untrusted values as `unknown` and validate before use. Never use `as any`, double assertions or broad suppressions to hide incorrect models. Treat typed I/O and user-defined predicates as claims requiring verification.
4. Use discriminated unions, real generic relationships, exhaustive handling and `readonly` inputs where meaningful. Do not manufacture type safety with caller-selected generics or unchecked assertions.
5. Use type-only imports/exports where appropriate and deliberate public type exports. Use `satisfies` to check conformance without replacing the expression's inferred type with the target type; inspect contextual inference where precision matters.
6. Consult [type modeling](references/modeling.md) and [compiler settings](references/compiler.md). Verify accepted and rejected examples with the actual checker and runtime tests where applicable.

Use javascript for runtime semantics, code-safety for proof obligations, software-design for API design and code-documentation for JSDoc. Do not weaken project checks or install new tools to avoid correcting a model. Report the actual verification and `any` unresolved type limitation.
