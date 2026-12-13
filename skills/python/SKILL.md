---
name: python
description: Implement or review Python library and application code involving idiomatic APIs, precise typing, runtime validation, modules, dataclasses, state, exceptions, iteration and resource lifetimes. Use for Python-specific decisions, not generic tooling setup, numerical research methodology or documentation-only edits.
---

# Python

Prefer explicit domain contracts and straightforward Python over ceremony or speculative abstractions.

1. Inspect the supported Python version, type checker, dependencies, public imports and current project conventions. Keep syntax and APIs compatible with the declared minimum version.
2. Use `snake_case` for functions, variables and modules, `PascalCase` for classes and named types, and `UPPER_SNAKE_CASE` for constants. Make public re-exports deliberate and private implementation boundaries clear.
3. Annotate public parameters and return types; infer obvious locals. Use `object` or an appropriate raw representation for untrusted data and validate before domain use. Preserve strict checking; avoid `Any`, unchecked casts and suppressions as substitutes for fixing the model.
4. Use functions for computations, dataclasses for meaningful records and classes for identity, state or invariants. Prefer simple composition, precise read-only interfaces and keyword-only options where they clarify behavior.
5. Make absence, expected domain outcomes, exceptions, mutation, iteration costs and resource ownership explicit. Use context managers and preserve error causes; never rely on `assert` for required runtime validation.
6. Consult [Python patterns](references/patterns.md) for modules, state, typing and iteration, and [failure and resource contracts](references/resources.md) for exception handling, lazy resources and concurrency. Verify with the project's actual type checker and tests.

Use code-safety for shared correctness rules, software-design for architecture and code-documentation for docstring syntax. Prefer existing standard-library and numerical capabilities after checking semantics. Package selection, exact versions and research-specific computation conventions remain outside this skill.
