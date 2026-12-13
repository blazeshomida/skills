# Language boundaries

## TypeScript and JavaScript

TypeScript assertions are compile-time claims, not runtime validators. Start with `unknown` at an untrusted boundary; narrow through actual checks or a validated parser. A user-defined type predicate can lie: verify its implementation covers the full claimed type. Do not cast a partially validated shape to the target.

Example (illustrative; not executed here):

```ts
interface Quantity {
  units: number;
}

function parseQuantity(value: unknown): Quantity {
  if (
    typeof value !== "object" ||
    value === null ||
    !("units" in value) ||
    typeof value.units !== "number" ||
    !Number.isSafeInteger(value.units) ||
    value.units < 0
  ) {
    throw new TypeError("Expected a nonnegative integer quantity");
  }
  return { units: value.units };
}
```

Check data at runtime even when a library exposes a typed JSON response. Preserve source types, use generics for real relationships, and use discriminated unions for meaningful outcomes. Prefer nullish checks when false, zero and empty strings are legitimate. Do not add non-null assertions or double assertions to disguise missing proof.

## Python

Python annotations and `typing.cast` do not enforce runtime types. Use actual checks or validated parsers, retain precise annotated public boundaries, and avoid `Any` or suppressions that bypass an incorrect model. Account for mutation and aliasing after narrowing; a guard that was true earlier may no longer hold. Preserve exception causes when translating errors. Use explicit checks for domain constraints, including the fact that Python booleans are integers when that distinction matters.

## Rust

Use safe interfaces by default. If unsafe Rust is required, follow the actual safety contract, ownership and aliasing obligations. Test with project tools appropriate to the primitive; a passing test suite alone is not a soundness proof.

## Source grounding

Accessed December 12, 2026.

- [TypeScript Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html): assertions are erased. [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html): control-flow analysis and exhaustive variants. Practical rule: derive types from real checks, not compiler silencing.
- [Python typing library](https://docs.python.org/3/library/typing.html): `cast` does not validate. [Typing guide: narrowing](https://typing.python.org/en/latest/guides/type_narrowing.html): mutability and user-defined guards can be unsafe. Practical rule: maintain checked facts through use.
- [Rustonomicon](https://doc.rust-lang.org/stable/nomicon/working-with-unsafe.html): soundness of unsafe implementation behind safe interfaces. This is a Rust guarantee, not a property of TypeScript or Python.

Compiler versions, strictness flags, lint rule names and framework exceptions belong to later language-specific migration and actual project configuration.
