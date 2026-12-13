# Rust API design and idioms

## Ownership and lifetimes

Borrow when the operation only observes or mutates a caller-owned value; accept ownership when consuming or retaining a value is part of the contract. Prefer `&str` and `&[T]` for read-only text and slices when sufficient, rather than requiring `&String` or `&Vec<T>`. Use `&mut` for exclusive mutable access. An owned result is appropriate when it must outlive its source. Lifetimes express relationships between references; they do not extend the underlying value's lifetime. Do not use static lifetimes, leaked allocations, unnecessary clones or `Rc/Arc` merely to force compilation.

Choose generic bounds based on actual required operations and output relationships. Use traits for established shared behavior and interoperability, not speculative extension points. Do not over-generalize every public function. Distinguish static dispatch from trait objects according to actual requirements; check dyn compatibility and ownership.

## Naming and visibility

Follow Rust naming: `snake_case` modules/functions/methods, `CamelCase` types/traits/variants, and `SCREAMING_SNAKE_CASE` constants. Keep internal modules and fields private where they enforce invariants; expose deliberate `pub` or `pub(crate)` surfaces. Use explicit re-exports for intended public paths. Do not equate `pub` with a commitment to stability independent of package policy.

Use `as_` for cheap borrowed conversions where appropriate, `to_` for more costly conversions that retain the original, and `into_` for consuming conversions. Ordinary getters typically omit `get_`. Respect established standard-library conventions rather than mechanically applying a naming prefix. Use `new`, `open`, `parse` or domain-specific constructors according to meaning.

## Results, iteration and numeric boundaries

Prefer `Option` when absence is expected and unambiguous; `Result` for recoverable failure. Use `?` when propagation preserves a useful error contract; add context or convert errors at the appropriate boundary. Use `From` for appropriate infallible conversions and `TryFrom` for fallible ones. Avoid `unwrap` or `expect` for recoverable external failures; an intentional panic for a violated internal invariant or test should be justified.

Use `iter`, `iter_mut` and `into_iter` to communicate borrowed, mutable or consumed iteration, following each type's actual contract. Iterator adapters are generally lazy; consumers drive computation and collection may allocate. Prefer a direct loop for complex branching or multiple effects. Use checked or fallible arithmetic/conversion when required; distinguish wrapping and saturating behavior from checked failure. Integer `as` conversions can truncate, so choose a checked conversion when loss is not permitted. Verify target-specific sizes and overflow behavior.

## Standard library prior art

[Vec source](https://doc.rust-lang.org/stable/src/alloc/vec/mod.rs.html) distinguishes pop's expected empty `Option` from reservation failure via `try_reserve` and explicitly documents capacity constraints. Use this as an example of selecting meaningful outcome contracts, not a mandate to use Vec for every collection.

Accessed December 12, 2026: [Rust Book: borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html), [lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html), [recoverable errors](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html), [API Guidelines: naming](https://rust-lang.github.io/api-guidelines/naming.html), [interoperability](https://rust-lang.github.io/api-guidelines/interoperability.html), [predictability](https://rust-lang.github.io/api-guidelines/predictability.html), [Iterator](https://doc.rust-lang.org/std/iter/trait.Iterator.html) and [TryFrom](https://doc.rust-lang.org/std/convert/trait.TryFrom.html). API guidelines are recommendations; compiler and library semantics depend on the project's supported release. Rust is a new specialization rather than a direct legacy legacy standards migration.
