# Documentation contracts and formatting

## Public contracts

Document the relevant subset of:

- Purpose, accepted values, formats, units, defaults and preconditions.
- Result semantics, absence, ordering, expected domain rejection and caller-visible failures.
- Mutation, I/O, persistence, scheduling, consistency, ownership and cleanup.
- Partial effects, atomicity, reversibility and retry guarantees.
- Complexity and performance when they affect use; specify whether a bound is worst-case, amortized or conditional.
- Stability, compatibility, information availability and externally defined behavior. State deviations from referenced APIs.

State what is promised separately from how it currently works. Tests, examples and implementation evidence must agree with the promise. Avoid promising rollback or retry safety without proof. Use the narrowest accurate description.

Prefer a canonical behavioral specification and link to it when detailed semantics exceed a reasonable docstring. Reference material should match the actual API structure; tutorial and conceptual material can live elsewhere.

## Comments and markers

Prefer clear names and straightforward code. Explain consequential constraints, rationale and proof obligations locally. Do not narrate obvious operations or preserve irrelevant history.

| Marker | Project convention |
| --- | --- |
| `SAFETY:` | Why an unchecked operation's exact obligations hold. Place by the operation. |
| `INVARIANT:` | What must remain true and which scope owns it. |
| `NOTE:` | Consequential context not evident from the code. |
| `TODO:` | Required unfinished work; resolve before merge unless an explicit deferral is accepted. |
| `FIXME:` | Known defect or limitation intentionally retained, with trigger or tracking context. |

These are proposed cross-language project conventions, not claims that all five markers are universal Rust requirements. In Rust, distinguish the public `# Safety` section (caller obligations) from a local `SAFETY:` justification for an unsafe block. A comment does not establish correctness by itself.

## Markdown and examples

- Use CommonMark-compatible prose where supported. Inline code formats identifiers, types, parameters, literals, exceptions, paths and commands.
- Use language-tagged fenced blocks, with a longer outer fence for nested examples. Prefer a real runnable example with required setup; add a rejected-use example when it teaches an important constraint. Use a harness that asserts the intended failure, not just any failure.
- Use compact tables for schemas, units, comparisons and state transitions; lists for independent constraints and ordered steps; blockquotes for consequential caveats.
- Use supported inline and display math; define symbols, assumptions and units. Do not assume a renderer supports GFM or mathematics; avoid unverified HTML.
- Keep paragraphs focused, heading levels and nesting meaningful, links descriptive, and source readable. Do not force empty sections or arbitrary length limits.
- Verify actual generated output when changing reference rendering. Source formatting is not proof of rendered support. Do not make examples the only place required conditions are explained.

## Evidence and provenance

Accessed December 12, 2026.

| Source | Observation and use |
| --- | --- |
| [Rust API documentation guidelines](https://rust-lang.github.io/api-guidelines/documentation.html) | Document error, panic and safety conditions explicitly. Apply only relevant failure categories in other languages. |
| [Standard library writing guide](https://std-dev-guide.rust-lang.org/development/how-to-write-documentation.html) and [Rustdoc tests](https://doc.rust-lang.org/rustdoc/documentation-tests.html) | Examples and doc tests can validate API use, including compile failures. Choose an equivalent supported mechanism in the target language. |
| [Vec source](https://doc.rust-lang.org/stable/src/alloc/vec/mod.rs.html) and [slice source](https://doc.rust-lang.org/src/core/slice/mod.rs.html) | Actual public safety obligations and local justifications appear separately. |
| [mem source](https://doc.rust-lang.org/src/core/mem/mod.rs.html) | `replace` explains a non-obvious implementation tradeoff with a concrete PR reference. |
| [BinaryHeap source](https://doc.rust-lang.org/src/alloc/collections/binary_heap/mod.rs.html) | Documents ordering constraints and bounded effects of a logic error, rather than implying a specific failure outcome. |
| [fs source](https://doc.rust-lang.org/src/std/fs.rs.html) and [process source](https://doc.rust-lang.org/src/std/process.rs.html) | Read and process output distinguish I/O errors from legitimate empty values or exit status. |
| [Diátaxis reference guidance](https://diataxis.fr/reference/) | Keep reference aligned with the product structure and separate it from tutorial content when useful. |

Rust source observations are examples, not general language guarantees. The compiler development guide's proposed unsafe-specific URL was unavailable in this research pass; no rule is attributed to it. The formatting and rendering requirements above carry forward the legacy documentation standard, including PR #4 formatting and rendering requirements.
