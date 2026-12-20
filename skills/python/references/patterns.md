# Python interfaces and state

## Naming and modules

- Use `snake_case` for parameters, methods and modules, `PascalCase` for types/classes and `UPPER_SNAKE_CASE` for constants and enum members. Preserve established abbreviations and compatibility names.
- A leading underscore signals a non-public name; it is not access control. Double-leading underscores implement name mangling in classes; use defined dunder protocols only for their actual semantics.
- Prefer ordinary modules until a package has genuine organizational needs. Keep imports first, avoid wildcard imports, cycles and import-time work. Use deliberate public re-exports and `__all__` where useful; do not treat `__all__` as privacy or security enforcement.
- Within a package, use direct local imports where they fit the project's import convention. Across module boundaries, import supported interfaces (including documented public submodules), not another owner's `_private` implementation. Treat `__init__.py` re-exports as intentional public surfaces, not mandatory facades for every package; verify import resolution and cycles. Retain framework and test-discovery layout constraints.
- Separate persistence, parsing, presentation and computation when responsibilities differ. Use standard protocols such as iteration, length and containment when the semantics genuinely fit.

## Types and runtime boundaries

Public parameters and returns should be annotated; preserve project strictness and use named types for consequential domain distinctions. For read-only collection access prefer a suitable abstraction such as `Sequence`, `Mapping` or `Iterable`, according to what is required. These constrain the interface, not necessarily the mutability of the underlying object. Use `Protocol` and generics for actual interoperability and type relationships; `runtime-checkable` protocols do not establish all signature or domain guarantees.

Annotations and `typing.cast` do not validate values. Prefer actual checks and validated construction. A user-defined type guard must be truthful for the type it claims, and checked facts can become invalid across mutation, callbacks or concurrent work. `NewType` is a static distinction rather than runtime domain validation. Do not introduce `Any` or ignore diagnostics to hide a wrong model. Contain untyped dependency values and establish checked boundaries.

```python
def parse_port(value: object) -> int:
    if type(value) is not int or not 1 <= value <= 65535:
        raise ValueError("Expected a port between 1 and 65535")
    return value
```

Illustrative legacy example; exact type check deliberately rejects `bool` and `int` subclasses. When subclasses should be permitted, explicitly account for `bool` before accepting integers. Verify actual checker narrowing and runtime behavior.

## State and computation

Prefer functions for transformations. Use a dataclass when named record semantics are useful; use frozen instances where appropriate, but freezing does not make nested objects immutable. Use `field(default_factory=...)` for per-instance mutable defaults and avoid shared mutable function defaults. Use enums for closed domain states where they help. A class or protocol is not required for every operation.

Use keyword-only arguments when positional options obscure meaning. Keep mutation visible; validate state transitions and preserve prior state on rejection when promised. Prefer comprehensions for direct transformations and loops for branching, mutation or multiple effects. Use generators for genuinely lazy work; distinguish iterable from single-pass iterator and disclose costly materialization. Prefer established numerical routines when they meet the required precision, missing-data and ordering contract. Measure performance before claiming an optimization.

## Sources and provenance

Accessed December 12, 2026: [PEP 8](https://peps.python.org/pep-0008/) for naming and contextual consistency; [Python data model](https://docs.python.org/3/reference/datamodel.html) for protocols, identity and mutation; [typing](https://docs.python.org/3/library/typing.html) and [typing narrowing guide](https://typing.python.org/en/latest/guides/type_narrowing.html) for static checking and its limits; [dataclasses](https://docs.python.org/3/library/dataclasses.html) and [control flow tutorial](https://docs.python.org/3/tutorial/controlflow.html) for default evaluation and record construction. The online docs may target a newer Python release: verify the project's supported version. Project choices reconcile legacy standards Python; shared safety, architecture and docstrings stay with their owners.
