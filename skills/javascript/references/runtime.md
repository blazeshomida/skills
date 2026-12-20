# JavaScript runtime patterns

## Modules and functions

- Use the project's established casing; use concise local names and meaningful qualifiers when units, roles or sources differ.
- Prefer named exports for reusable library APIs. Default exports are reasonable for a single primary capability or required framework entrypoint. Keep re-exports deliberate and import supported dependency paths rather than undocumented internals.
- Keep imports first and the main exported behavior easy to find. Place helpers and constants near their owners. Avoid cyclic dependencies and hidden I/O, registration or global mutation at import time, except explicit entrypoints.
- Within a cohesive module, prefer direct local imports when they clarify ownership. Across modules, use the supported entrypoint or public subpath; an alias or barrel does not itself enforce a boundary. Verify actual package exports, resolution and runtime behavior, including cycles or import-time effects. Use existing boundary tooling when warranted; do not add re-export files to every directory.
- Where a barrel is appropriate, the legacy project preference is `mod.ts` in Deno and `index.ts` or `index.js` in other ecosystems. These are naming conventions, not required runtime entrypoint names. Check actual package exports and resolution. Underscore-prefixed private modules are a project convention, not language-enforced privacy.
- Use straightforward functions for independent transformations; separate validation, persistence, formatting and domain computation when responsibilities differ. Prefer an options object for multiple optional parameters. Use data-last curried helpers only when composition is a real goal; direct calls remain the default for ordinary app code.

## Absence and failure

By project convention, `undefined` represents an omitted optional value and `null` an intentional domain absence when the contract distinguishes them. External protocols can use different conventions. Prefer `??` only when both `null` and `undefined` should trigger a default. Optional chaining is not validation. Preserve valid zero, false and empty-string inputs. Catch only errors you can handle or translate; use cause/context when supported and avoid exposing secrets.

## Iteration and data

| Intent | Prefer |
| --- | --- |
| Transform elements | `map` |
| Select matching elements | `filter` |
| Find first matching element | `find` |
| Test any/all | `some` / `every` |
| Accumulate a meaningful value | `reduce` or direct loop |
| Branch, await, mutate or perform multiple effects | `for...of` |

Use arrays for ordered collections and objects for named fields; use tuples only when position has a stable contract. Prefer direct loops over chains that obscure effects. Sparse arrays have method-specific behavior: do not assume every method visits holes identically. Object/array spread is shallow; copying a collection does not isolate nested objects. Methods such as `sort`, `reverse` and `splice` mutate; choose non-mutating alternatives only where supported or copy before mutation. A `const` binding does not freeze its object.

Check numerical validity, rounding, units and range where consequential. Number arithmetic is floating-point, not exact decimal arithmetic; safe integer bounds matter. Do not select `BigInt`, scaled integers or decimal libraries without checking the domain's precision and serialization requirements.

## Async work

Use sequential awaits for ordering, rate limits, dependencies and shared state. Use `Promise.all` when all operations can safely run concurrently and the aggregate success contract fits; rejection does not cancel underlying operations, roll back side effects or bound concurrency. `Promise.allSettled` reports settled outcomes but does not enforce recovery. Choose a bounded concurrency mechanism when resources or external limits require it. `AbortSignal` only works when the underlying API honors it; cancellation is not automatic rollback.

```js
// Illustrative: order and a shared rate constraint require sequential work.
for (const row of rows) {
  await importRow(row);
}
```

This alone does not enforce an interval-based rate limit; use the project's actual limiter when needed. Avoid `forEach` with async callbacks for work that must be awaited. Use `try/finally` or the project's supported resource-management mechanism for cleanup. Document deliberate detached work and ensure its failure is handled.

## Sources and provenance

Accessed December 12, 2026. Language/runtime facts come from [ECMAScript control abstraction objects](https://tc39.es/ecma262/2026/multipage/control-abstraction-objects.html), [MDN promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises), [Promise.all](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all), [modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules), [arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array) and [nullish coalescing](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing). MDN is explanatory guidance, not a host runtime compatibility guarantee. Project defaults and conventions are reconciled from legacy standards JavaScript; shared naming, architecture and documentation remain with their owners. Check actual supported editions and host APIs before adopting new syntax.
