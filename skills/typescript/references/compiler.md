# Compiler and module compatibility

Inspect the installed compiler, inherited TSConfig, build pipeline and supported runtimes. Strict is the project default. Do not assume `strict` enables every correctness option or that no diagnostic implies runtime compatibility.

| Option | Relevant effect |
| --- | --- |
| `strict` | Enables the `strict` family of checks; exact membership can vary by compiler release. |
| `exactOptionalPropertyTypes` | Makes assigning `undefined` to an optional property distinct from omitting it unless `undefined` is allowed by the declared type. Reads may still be `undefined`. |
| `noUncheckedIndexedAccess` | Adds possible `undefined` for unchecked indexed reads, including arrays and undeclared index-signature keys. |
| `noImplicitOverride` | Requires explicit override markers in applicable subclass overrides. |
| `noPropertyAccessFromIndexSignature` | Requires indexed syntax for properties known only from an index signature. |
| `noFallthroughCasesInSwitch` | Diagnoses nonempty fallthrough cases. |
| `noUnusedLocals` / `noUnusedParameters` | Reports unused declarations and parameters with compiler-specific exemptions. |

Additional checks for unreachable code and unused labels are valuable where enabled. These are preferred correctness checks in the existing starters, not instructions to overwrite a project's configuration. Do not suppress a real bug merely to satisfy one option.

## Imports and runtime boundaries

Use `import type` and `export type` for symbols that are used only as types; import runtime values separately when needed. Do not rely on type-only imports for side effects. Ensure barrel files and generated declarations expose only supported APIs. Match module resolution, package export conditions and extension conventions to the actual runtime/build system.

With `verbatimModuleSyntax`, imports/exports marked type are erased according to the compiler rules; value imports generally remain and incompatible module formats are diagnosed. Preserve a project's compatible module setup; this option is not a universal safety requirement. TanStack Start specifically warns that enabling it can leak server code into client bundles. Preserve the existing exception for such projects and verify the applicable framework version and production client/server outputs before changing it. Type-only imports and import protection do not replace authorization or runtime secret isolation.

A TypeScript target or lib declaration does not polyfill an API. Check supported JavaScript engines, build target, environment-specific globals and dependencies. Prefer existing type-check and build commands; verify consumer import paths and declarations where relevant.

## Sources

Accessed December 12, 2026. [TSConfig reference](https://www.typescriptlang.org/tsconfig/), [exactOptionalPropertyTypes](https://www.typescriptlang.org/tsconfig/exactOptionalPropertyTypes.html), [noUncheckedIndexedAccess](https://www.typescriptlang.org/tsconfig/noUncheckedIndexedAccess.html), [verbatimModuleSyntax](https://www.typescriptlang.org/tsconfig/verbatimModuleSyntax.html), and [TanStack Start build-from-scratch guide](https://tanstack.com/start/latest/docs/framework/react/build-from-scratch). Framework guidance is version-dependent; do not generalize the exception to all React, TypeScript or Vite projects. Project-specific choices, versions and lint configuration remain owned by repository config and future project-setup guidance.
