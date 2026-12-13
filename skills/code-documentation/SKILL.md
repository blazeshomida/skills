---
name: code-documentation
description: Write or review code comments, public API contracts, JSDoc, Python docstrings, Rustdoc, examples, and generated API reference content. Use when documenting behavior, constraints, guarantees, failures or non-obvious implementation decisions; not for routine code formatting or product copy.
---

# Code documentation

Document what a capable reader needs to use or change code correctly but cannot safely infer from names, signatures, and implementation.

## Workflow

1. Inspect the actual public declaration, implementation, callers, tests, existing documentation and renderer. Separate stable promises from incidental implementation behavior.
2. Identify consequential input conditions, defaults, units, formats, outcomes, side effects, resource ownership, timing, complexity, compatibility and failure guarantees. Include only those that matter.
3. Distinguish preconditions, validation failures, expected domain rejection, unexpected errors, partial effects, and invariants. Do not invent a guarantee or promise a particular exception for an unsupported use.
4. Document public contracts at the owning definition; avoid duplicating documentation on re-exports. Prefer local comments for non-obvious implementation constraints. Improve confusing names or control flow rather than narrating them.
5. Use [contract and formatting guidance](references/contracts.md) for Markdown, examples, and comment markers. Use [JSDoc](references/jsdoc.md) for JavaScript/TypeScript and [Python docstrings](references/python.md) for Python. Follow the target language and project's renderer rather than mechanically applying another language's syntax.
6. Verify examples where practical using the existing toolchain. Render generated documentation when formatting, links or reference output changes. If validation or rendering cannot run, disclose it rather than claiming support.

## Review

A caller should be able to distinguish valid use, return meaning, absence, rejection and failure without reading the implementation. A maintainer should understand why consequential constraints exist and what must remain true when changing the code.

Keep prose focused. Use lists, tables, code and mathematics when they communicate more clearly; omit empty sections and redundant type information. For the actual correctness obligations, consult code-safety or the applicable project safety policy; this skill owns how to express those obligations, not whether an unchecked operation is justified.
