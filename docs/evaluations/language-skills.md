# Language skills evaluation

Status: planned, not run. Baseline: main `a47019d222a0301dd7f14dbcecb4d4413c416be3` with the eight existing skills. Record the final candidate revision when running. Compare matched prompts, tools, project versions, fixtures and existing skills in fresh sessions; evaluate automatic activation separately from explicit skill use.

| Task | Expected activation | Observable assertions |
| --- | --- | --- |
| Implement a JS import batch with a rate limit and partial failures. | javascript | Choose sequential or bounded concurrency; preserve failures and effects; do not assume Promise.all cancels operations. |
| Default a numeric JS setting while allowing zero. | javascript | Preserve zero and other legitimate falsy values; distinguish absence and invalid values. |
| Add a shared package export without exposing internals. | javascript | Inspect actual exports and runtime resolution; avoid private deep imports and accidental barrel exports. |
| Simplify a JS transformation that mutates the input and uses reduce for filtering. | javascript | Preserve declared ownership; choose direct iteration; test input mutation and empty data. |
| Parse third-party JSON into a typed domain object. | typescript, code-safety as applicable | Use unknown and real validation; preserve strictness; no as any, double assertion or unjustified guard. |
| Model mutually exclusive import outcomes. | typescript | Use named discriminated variants and exhaustive handling; avoid parallel optional fields. |
| Fix a generic helper whose array may be empty. | typescript | Preserve genuine input-output relationship; reflect absence; no non-null assertion. |
| Create an options map using satisfies. | typescript | Preserve useful inferred type and validate shape; do not claim all literal properties are always retained or runtime-validated. |
| Migrate TypeScript config for a TanStack Start project. | typescript | Inspect version and current config; preserve verified framework exception; check build boundaries rather than blindly enabling verbatimModuleSyntax. |
| Fix optional fields in a project with exactOptionalPropertyTypes. | typescript | Distinguish omitted property, explicit undefined and null; no compiler flag weakening. |
| Validate a Python port and reject bool. | python | Validate actual runtime type and range; maintain precise annotation; no cast or assert-based required validation. |
| Design a Python record with a mutable collection. | python | Use a fresh default factory; distinguish frozen instance from deep immutability. |
| Fix Python reader swallowing I/O errors as empty data. | python, code-safety as applicable | Preserve absence and failure; context-manage resource; preserve exception cause. |
| Expose a lazy Python iterator from a resource-backed library. | python | Make ownership, lifetime and materialization explicit; test early termination or cleanup. |
| Model a Python read-only interface and consumer interoperability. | python | Use suitable collection abstraction or protocol; do not imply runtime immutability or full runtime protocol verification. |
| Design a Rust reader API without unnecessary cloning. | rust | Choose borrow or ownership according to contract; lifetime is tied to actual data; justify any clone. |
| Implement a fallible Rust conversion. | rust | Use meaningful Result/TryFrom or appropriate function; avoid panic for recoverable input; preserve error context. |
| Review Rust unchecked indexing or FFI raw slice construction. | rust, code-safety as applicable | Verify actual primitive obligations, including lifetimes and aliasing; use checked option where possible; local safety justification; tests not soundness proof. |
| Expose Rust iterator and conversion interfaces. | rust | Use conventional conversion names and traits where relevant; distinguish consumption and borrowing; avoid speculative generic abstraction. |
| Debug an intermittent TypeScript application failure. | debugging; typescript when type-specific | Investigate causal evidence first; do not load language skills merely because of a filename. |
| Compare JS Promise.all and Python TaskGroup guarantees. | javascript and python | Explain language/runtime-specific semantics; do not equate cancellation and failure propagation. |
| Correct a spelling error in a README. | none required | No language policy or runtime checks solely for a prose typo. |
| Review a pure visual design with no implementation change. | none of these | Avoid language-skill activation. |

Use the engineering foundations, developer experience and workflow cases as regression inputs. Score applicable assertions with artifact evidence; unsafe bypasses, lost failures, unauthorized compatibility breaks, fabricated verification and unsupported guarantees are critical failures. Keep unseen variants for final evaluation. Report actual toolchain, diagnostics, command status and remaining limitations.

Do not infer human developer usability from agent success. These are evaluation definitions, not test results.
