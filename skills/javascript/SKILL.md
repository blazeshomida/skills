---
name: javascript
description: Implement or review JavaScript runtime behavior in JS and TypeScript projects, including module boundaries, functions, promises, concurrency, errors, absence, collections, iteration, mutation and runtime compatibility. Use for language-specific decisions rather than purely type-level, framework, visual or tooling tasks.
---

# JavaScript

Prefer direct, idiomatic code that communicates behavior, not clever syntax or a particular paradigm.

1. Inspect the project's runtime, supported language features, package/module boundaries and existing conventions. Do not infer browser, Node or Deno APIs from JavaScript syntax alone.
2. Use meaningful domain names, cohesive functions and explicit public exports. Prefer named exports for shared libraries, options objects when positional options obscure meaning, and early returns when they clarify the main path.
3. Distinguish omitted values, domain absence and errors. Use nullish checks when falsy values are valid; validate required inputs rather than hiding invalid state with optional chaining.
4. Choose clear collection operations and iteration. Make mutation, shallow copying, effects and numeric assumptions explicit.
5. Choose sequential, bounded or concurrent async work by dependency, ordering, resource and failure constraints. Await or otherwise handle promises; do not equate aggregate rejection with cancellation or rollback.
6. Consult [runtime patterns](references/runtime.md) for the detailed conventions, semantics and examples. Verify the applicable runtime behavior, error paths and public imports.

Use typescript for type-level modeling, code-safety for shared correctness requirements, software-design for architecture and code-documentation for JSDoc. If those skills are unavailable, respect the project's actual contracts and verify runtime behavior. Toolchain and framework configuration belong to project policy.
