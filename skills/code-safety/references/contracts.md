# Correctness and failure contracts

## Separate obligations

| Concept | Question |
| --- | --- |
| Caller precondition | What must the caller establish before invoking this operation? |
| Validated condition | What will the API actually check, and how does it reject invalid input? |
| Invariant | What must remain true across permitted state changes? |
| Postcondition | What is guaranteed on a stated outcome? |
| Failure guarantee | What state, resources, or effects remain after rejection or failure? |

Do not turn a caller obligation into a promise of a specific exception unless implemented. Do not conflate invalid data, expected domain rejection, logic error, recoverable I/O failure and undefined behavior.

## Prove unchecked operations locally

Prefer safe/checked operations. For a justified escape hatch, identify the exact primitive contract, enumerate required conditions, show where each is established, and verify that intervening effects cannot invalidate it. Restrict access and document ownership/lifetime/concurrency constraints where relevant. Keep the proof next to the operation using a `SAFETY:` comment; if proof depends on a shared invariant, reference its owner. Recheck the proof whenever the surrounding code changes. Runtime checks and static analysis complement, but do not exhaustively prove, correctness.

Expected rejection can be a typed result rather than an exception when it is a normal domain outcome. Unexpected failures should propagate or be translated with cause/context. Catch only failures that can be handled meaningfully; never use an empty collection as a generic error fallback. Document partial writes, rollback, cleanup, idempotency and retry behavior only when supported.

## Actual Rust source examples

Inspected rendered standard-library source on December 12, 2026; links track upstream documentation, not a vendored revision. These are examples, not cross-language guarantees.

| Source / symbol | Observation | Transferable rule |
| --- | --- | --- |
| [alloc/vec](https://doc.rust-lang.org/stable/src/alloc/vec/mod.rs.html), `from_raw_parts` | Public safety obligations and local forwarding justification; extension code updates length after initialization. | Invariants must survive every mutation and failure path; forwarding an obligation is not validation. |
| [core/slice](https://doc.rust-lang.org/src/core/slice/mod.rs.html), `get_unchecked` | Caller indexing obligation is distinct from facts guaranteed by a safe reference. | State which facts the interface supplies and which require proof. |
| [core/ptr](https://doc.rust-lang.org/stable/src/core/ptr/mod.rs.html), `copy_nonoverlapping` | Alignment, validity and overlap are consequential obligations. | Check all primitive preconditions; a valid type alone may not suffice. |
| [core/mem](https://doc.rust-lang.org/src/core/mem/mod.rs.html), `replace` | Safe interface uses internal unsafe implementation and explains a performance tradeoff. | Encapsulate exceptional implementation and justify complexity with evidence. |
| [BinaryHeap](https://doc.rust-lang.org/src/alloc/collections/binary_heap/mod.rs.html) | Mutating relative ordering is a logic error with an explicitly bounded effect, not undefined behavior. | Document invariant violations and failure containment distinctly. |
| [std/fs](https://doc.rust-lang.org/src/std/fs.rs.html), `read` | Returns a result and propagates meaningful open failure rather than returning empty bytes. | Preserve failure versus valid empty result. |
| [std/process](https://doc.rust-lang.org/src/std/process.rs.html), `Command::output` | I/O result is distinct from the child exit status stored in output. | A successful operation can report a negative domain outcome. |

[Rustonomicon, Working with Unsafe](https://doc.rust-lang.org/stable/nomicon/working-with-unsafe.html) describes soundness of safe interfaces backed by unsafe Rust. Do not infer equivalent memory-safety properties for other languages. Legacy TypeScript, Python and JavaScript motivate the cross-language policy; the stronger prohibition on deliberate bypasses is an explicit project decision.
