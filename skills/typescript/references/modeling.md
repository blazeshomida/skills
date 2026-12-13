# Type modeling

## Public contracts

Annotate exported function parameters and returns, public fields, named options and result objects as a default; annotate exported constants when the public type is non-obvious or needs stability. Preserve useful inference for locals and intentional literal-valued exports. Check generated declarations and consumer usage rather than only implementation compilation.

Use interfaces for ordinary object contracts, aliases for unions, function signatures, tuples, mapped and conditional types. Use named types when they clarify the domain; structural compatibility does not itself enforce semantic units or invariants. Model meaningful variants with a stable discriminator; prefer explicit exhaustive handling when all variants must be processed.

```ts
type ImportResult =
  | { ok: true; imported: number }
  | { ok: false; reason: "missing_header"; header: string }
  | { ok: false; reason: "invalid_row"; row: number };
```

Illustrative; not compiled here. Avoid optional fields that permit invalid combinations. Use a `const` object plus a derived union when an enum-like runtime mapping is useful; literal unions suffice when no runtime mapping is needed. This is a project preference, not a ban on enums or a language guarantee that an object is immutable.

## Boundaries and assertions

Accept `unknown` for untrusted inputs, then validate every relevant field and domain condition. A generic JSON parser cannot prove the caller's chosen type; a type predicate or assertion function can be unsound. Build a checked value from verified inputs or use the project's validated schema mechanism. Avoid `any` in authored domain code. If a third-party declaration exposes `any`, contain it as `unknown` immediately instead of propagating it or casting it to the intended type.

Do not use non-null assertions, double assertions, `ts-ignore`, or weakening compiler flags to compensate for missing proof. When an exceptional assertion is genuinely unavoidable under the shared code-safety policy, localize and document the established invariant; verify its validity through mutation and aliasing. Prefer source-type corrections and checks. A targeted `expect-error` in a negative type test is not a license to suppress a production error; verify it fails for the intended reason.

## Inference and generics

Use generics to express actual relationships. Use descriptive parameter names where a single letter is unclear. Avoid a generic that appears only in the result and promises knowledge not supported by input or validation.

```ts
function first<T>(values: readonly T[]): T | undefined {
  return values[0];
}
```

Readonly constrains operations through a typed reference; it does not make aliased runtime data immutable. A narrowed mutable property may change after a callback or external effect; preserve checked facts locally when needed. Distinguish optional properties from required properties permitting `undefined`. Match index access and absence to the actual compiler settings.

Use `satisfies` for conformance checking and useful inferred types. It is not runtime validation or a blanket guarantee that every literal remains literal; contextual typing and widening still matter. Add `const` assertions when a literal contract warrants their `readonly` type effects; they do not freeze runtime data.

## Sources and provenance

Accessed December 12, 2026. [TypeScript narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html), [type compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html), [declaration guidance](https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html), and [4.9 satisfies](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html) support the language rules. Use current installed compiler behavior and public declarations rather than assuming a future release applies. Defaults for interface/type preference, explicit exports, no deliberate bypass and readable generics reconcile legacy standards TypeScript, the user's conventions and existing code-safety policy. Do not infer nominal validation or runtime guarantees from structural types.
