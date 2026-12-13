# JSDoc

Apply shared documentation judgment first. These syntax conventions preserve the project's legacy JSDoc standard.

- Document exported functions, classes, types, interfaces, meaningful constants and public modules at the source. Use internal JSDoc only for shared non-public behavior that benefits from generated or hover documentation.
- Start each public block with a concise behavior summary, then separate extended prose and tag groups with blank lines. Put tags after prose.
- Do not repeat TypeScript types with Closure-style type annotations. JavaScript JSDoc type annotations can serve a real typing purpose.
- Document meaningful units, input constraints, defaults, mutation, timing, I/O, ordering, caching and performance; avoid tags that just repeat names or types.

| Tag | Use |
| --- | --- |
| `@param` | Non-obvious meaning, constraint, format or unit. |
| `@returns` | Result semantics, absence, variants, ordering or units. |
| `@throws` | Caller-visible thrown error and triggering condition. Distinguish promise rejections and non-throwing outcomes in the contract. |
| `@example` | Titled, minimal usage example; language-tagged fence when supported. |
| `@deprecated` | Reason, replacement (if any) and removal timing or condition when known. |
| `@see` | Related public API deserving a separate link. |
| `@module` | Public module context and relationship of exports. |

Use other tags only when the project's renderer or type tooling supports them and they add value. Use inline `{@link Symbol}`, `{@linkcode Symbol}` or `{@linkplain Symbol}` when supported; verify resolution to public symbols. Document re-exports once unless the re-export changes meaning. Module examples should explain how exports work together without duplicating per-symbol text.

Every example has a short descriptive title (e.g. Basic usage.). Include imports and setup if needed. Use the existing compiler/doc tool to check examples and render tag output. Do not confuse a documentation tag with runtime validation.

Source: [JSDoc throws tag](https://jsdoc.app/tags-throws), accessed December 12, 2026, documents supported exception descriptions. The tag selection and titled examples are repository preferences from the legacy standard, not universal JSDoc requirements.
