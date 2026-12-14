# Python docstrings

Apply shared documentation judgment first. The conventions below carry forward the legacy Python docstring standard.

## Source format

- Triple double quotes; concise summary ending in a period. Prefer imperative summaries for functions and methods as a project default; describe classes/properties as the concepts they represent.
- Separate extended prose with a blank line. Default to Google-style headings and four-space indentation for entries, unless an explicit compatible project standard applies.
- Include only meaningful sections, in the following order when applicable.

| Section | Content |
| --- | --- |
| Args | Meaning, units, restrictions, defaults. |
| Attributes | Public fields with non-obvious semantics. |
| Returns | Result, variants, absence, ordering. |
| Yields | Meaning of yielded values. |
| Raises | Caller-visible exception type and triggering condition. |
| Notes | Guarantees, timing, mutation, formulas, compatibility. |
| Examples | Minimal representative calls and expected results. |
| References | Authoritative specifications or literature. |
| See Also | Related public APIs. |

Keep ordinary source labels such as `name: Description.` rather than inserting Markdown code spans into structured entry names. A supporting reference renderer should display argument, attribute and exception labels as code-formatted list entries, including continuation content. Use code spans in prose. Preserve Markdown block indentation and blank lines inside sections; use a raw docstring for mathematical backslashes when appropriate, or escape strings correctly.

## Failure and rendering

Document supported validation exceptions in Raises, meaningful non-exception outcomes in Returns/Yields, and partial effects, rollback, resource cleanup or retry limitations in Notes/prose when applicable. Do not promise specific exceptions for unsupported use. Do not duplicate types obvious from annotations unless tooling requires it.

Public library references should expose actual qualified names, signatures, argument semantics and related operations. Include mathematical definitions, initialization conventions and information availability when relevant. Verify renderer output, links, math, list layout, code formatting and nesting using real generated references. A Markdown code fence in a Python string is not executed by doctest; choose the appropriate example harness.

Example (illustrative; not executed here):

```python
def fraction(part: int, total: int) -> float:
    """Return the proportion of a whole.

    Args:
        part: Count between zero and `total`, inclusive.
        total: Positive population count.

    Raises:
        ValueError: If the counts are outside the valid range.

    Examples:
        >>> fraction(3, 4)
        0.75
    """
    if total <= 0 or not 0 <= part <= total:
        raise ValueError("Invalid population counts")
    return part / total
```

Sources accessed December 12, 2026: [Google Python style guide](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings) for structured docstrings and comments; [Rust API documentation guidelines](https://rust-lang.github.io/api-guidelines/documentation.html) for explicit failure contracts. Section ordering, imperative summaries, code-formatted rendered labels and mathematical rendering are project conventions preserved from legacy standards, not claims about Google or Python requirements.
