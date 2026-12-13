---
name: rust
description: Implement or review Rust code involving ownership, borrowing, lifetimes, traits, conversions, enums, iterator contracts, Result and Option, module visibility, unsafe code and FFI. Use for Rust-specific interface and correctness decisions rather than routine prose or generic project setup.
---

# Rust

Use Rust's ownership and type system to express actual resource, state and interface obligations.

1. Inspect the crate's edition, minimum supported Rust version, targets, features, public exports, tests and actual dependencies. Do not assume nightly or newly stabilized APIs are available.
2. Choose ownership, shared borrowing or exclusive borrowing from the caller's intended resource lifetime and mutation contract. Avoid adding clones, shared ownership or locks solely to silence the borrow checker.
3. Use idiomatic names, private internals, structs and enums for meaningful data/state, and traits for real shared behavior. Prefer standard collection, iterator and conversion interfaces where their semantics fit.
4. Use `Option` for meaningful absence and `Result` for recoverable errors; preserve useful errors and explicit failure semantics. Use checked operations when input or arithmetic may be invalid. Do not assume a panic, abort or overflow policy is uniform across builds.
5. Prefer safe Rust. When unsafe is genuinely justified, consult [unsafe obligations](references/unsafe.md), verify the exact primitive and FFI contracts, isolate the block and document its `SAFETY` justification. Tests alone cannot establish soundness.
6. Use [API patterns](references/api.md) for naming, ownership and interoperability; verify with the project's compiler, tests and appropriate diagnostics.

Use code-safety for cross-language obligations, software-design for architecture, and code-documentation for public contracts. Rust-specific guarantees must not be generalized to TypeScript or Python. Exact cargo configuration, tools and dependency versions remain project decisions.
