# Unsafe Rust obligations

Unsafe is not permission to violate the language's rules. It permits operations whose safety depends on obligations the compiler cannot fully verify. A safe public API must be sound for all permitted safe callers, including safe callers providing unexpected inputs.

## Review a proposed unsafe operation

1. Identify the exact operation and its documented safety contract for the supported version. Prefer a checked standard-library alternative. Establish a concrete need for unsafe rather than assuming an unchecked operation is faster.
2. Enumerate pointer validity, initialization, alignment, aliasing, allocation and lifetime obligations where relevant. Consider zero-sized values, length/size overflow, mutation, panic/unwinding, drop, cross-thread access and FFI ownership. The actual primitive determines the required conditions.
3. Establish each condition before the operation; verify that callbacks, concurrent access or intervening mutation cannot invalidate it. Keep the unsafe block small. Explain the proof using a local `SAFETY:` comment that connects to the actual conditions. For an unsafe function, document caller obligations in a public `# Safety` section when applicable. For unsafe trait implementations, verify the trait contract for all permitted instances.
4. Encapsulate unsafe internals behind a safe interface only when the interface can maintain every obligation. Do not require callers of a safe method to uphold an undocumented safety condition.
5. Verify with appropriate tests and available tools such as Miri or sanitizers when compatible and authorized. These can detect particular defects but do not prove soundness. State unverified target or FFI assumptions and do not endorse a safety-critical implementation based solely on passing tests.

In Rust 2024, `unsafe_op_in_unsafe_fn` warns by default about unsafe operations in unsafe functions without explicit unsafe blocks; follow the project's edition and lint policy, and prefer explicit local blocks regardless. Do not suppress diagnostics to avoid establishing an obligation.

## Concrete prior art and limitations

The standard library's `Vec` implementation uses checked interfaces around internal pointer operations, documents capacity and initialization invariants, and distinguishes empty `pop` from an invalid unchecked access. A raw slice constructor requires more than a pointer being non-null: consult the exact raw-parts contract, including alignment, allocated range, initialized elements, reference lifetime and aliasing. Do not reuse a proof from `Vec` for unrelated ownership or FFI layouts.

Sources accessed December 12, 2026: [Rust Reference: undefined behavior](https://doc.rust-lang.org/stable/reference/behavior-considered-undefined.html), [Rustonomicon: Working with Unsafe](https://doc.rust-lang.org/nomicon/working-with-unsafe.html), [Edition Guide: unsafe_op_in_unsafe_fn](https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-op-in-unsafe-fn.html), [slice::from_raw_parts](https://doc.rust-lang.org/core/slice/raw/fn.from_raw_parts.html), and [Vec source](https://doc.rust-lang.org/stable/src/alloc/vec/mod.rs.html). These establish Rust-specific obligations; some unsafe details remain subject to language evolution. Use actual supported-version documentation and the existing code-safety policy, not a generic checklist alone.
