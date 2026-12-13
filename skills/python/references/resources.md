# Failures, resources and concurrent work

## Outcome contracts

Use appropriate standard exceptions for invalid arguments, invalid transitions and operational failures; use a more specific domain exception when the caller genuinely needs that distinction. `None` represents intentional absence when unambiguous. Represent expected business outcomes with results or state when they are routine alternatives; do not classify every unsuccessful business outcome as a software error.

Catch only exceptions that can be handled or meaningfully translated. Use `raise ... from error` for explicit causal context when translating, or bare `raise` to preserve the current exception. Never return an empty collection to conceal a read or parse failure. The `assert` statement is useful for internal assertions and tests, but optimization may disable it; required validation needs ordinary executable checks.

## Resource ownership

Use `with` or `async with` for deterministic cleanup under the supported resource contract. For a dynamic number of resources, `ExitStack` or `AsyncExitStack` can make ownership and cleanup explicit. Inspect whether a context manager suppresses exceptions and whether cleanup can itself fail. A context manager is not an automatic transaction or rollback guarantee.

Lazy iterators that depend on open files, sockets or database cursors must keep the resource available while iterated. Avoid returning a generator over a file that has already closed. Document who closes an iterator and what happens on early termination, exceptions and partial consumption. Prefer explicit ownership or context-managed iteration where cleanup matters.

## Async work

Use the project's actual asynchronous runtime and avoid blocking its execution thread with synchronous I/O. Match concurrency to resource limits, dependencies and side-effect guarantees. In `asyncio`, `TaskGroup` (available from Python 3.11) provides a structured task lifetime: qualifying child failures cancel remaining tasks and are propagated after tasks settle; cancellation is cooperative, not rollback. `asyncio.gather`'s default behavior differs: propagation of an exception does not automatically cancel all other awaitables. Inspect exception groups, cancellation and cleanup behavior against the installed version. Do not swallow `CancelledError` accidentally or assume JavaScript `Promise.all` provides `TaskGroup`'s semantics.

## Sources and example

Accessed December 12, 2026: [contextlib](https://docs.python.org/3/library/contextlib.html), [CPython contextlib source](https://github.com/python/cpython/blob/main/Lib/contextlib.py) (ExitStack example of cleaning already-opened files if a later open fails), and [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html). Compare [MDN Promise.all](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all) for cross-language concurrency tradeoffs. These sources describe specific library semantics, not a guarantee of application atomicity. Exception chaining, failure representation and cleanup preferences carry forward the legacy standards Python standard. Confirm supported Python version and test the actual cleanup and failure paths.
