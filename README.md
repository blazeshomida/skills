# Skills

A collection of reusable agent skills for software engineering, design, research, and related workflows.

Skills follow the [Agent Skills specification](https://agentskills.io/specification).

## Contents

- [Use the skills and browse the catalog](docs/usage.md)
- [Repository instructions](AGENTS.md)
- [Behavioral evaluation pilot](docs/evaluations/README.md)

Copy any skill directory under `skills/` into your own agent setup, or install the collection as a Claude Code plugin (see [usage](docs/usage.md#claude-code-plugin-marketplace)). Project-specific configuration and explicit local instructions take precedence over these skills.

## Structural validation

Validation reuses the [Agent Skills reference library](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref) for frontmatter parsing, required fields, naming, and length limits. Narrow supplemental checks cover optional field types and empty compatibility values that this upstream revision does not validate. The validator also accepts an explicit allow-list of host fields beyond the specification, currently Claude Code's `disable-model-invocation` with the literal value `true` or `false`; every other unknown field is still rejected. Hosts that do not recognize an allowed field may ignore or reject it. StrictYAML is already required by upstream; no second YAML parser is installed. The reference library is Apache-2.0 licensed; the Markdown parser is MIT licensed.

Repository policy additionally requires a nonempty collection, an exact-case `SKILL.md` in every immediate child directory of `skills/`, no symlinks, readable UTF-8 Markdown, and existing local link targets contained within each skill. These packaging policies go beyond the specification. Ordinary files directly under `skills/` are ignored.

Use [uv](https://docs.astral.sh/uv/) 0.13.15 and Git. Python 3.11+ is supported; CI runs Python 3.11 and 3.13. From the repository root:

```bash
uv sync --locked
uv run --locked python -m unittest discover -s tests -v
uv run --locked python scripts/validate_skills.py
```

The validator optionally accepts a collection directory: `uv run --locked python scripts/validate_skills.py /path/to/skills`. Invalid collections print diagnostics to stderr and return a nonzero status.

The first installation requires GitHub and the Python package index. `pyproject.toml` and `uv.lock` pin the upstream commit and resolve all runtime dependencies for both local use and CI. This small Python tooling project reuses upstream directly; it needs no application build or additional test framework. To deliberately update dependencies, edit the upstream revision or constraints as needed, run `uv lock --upgrade`, review the lockfile, and repeat the checks above.

The local checker parses CommonMark links and images, including reference links, in `*.md` documents. It resolves percent-encoded relative paths from the containing document and ignores code examples, external URLs, and fragment-only links. Links from `SKILL.md` resolve from the skill root. Nested documents use normal Markdown relative-path semantics. This does not enforce the specification's guidance to keep reference chains shallow.

This is a structural gate, not a security audit or behavioral evaluation. It does not check remote links, anchor existence, raw HTML links, bare paths in prose or code, script syntax, dependency completeness inside skills, instruction quality, or host runtime compatibility. Upstream YAML acceptance and name normalization remain authoritative; this is not a complete independent specification conformance checker. Path casing beyond the entrypoint depends on the filesystem; Linux CI is authoritative for case-sensitive link resolution. Skill code is not executed.

## Behavioral evaluation

Use the [evaluation pilot](docs/evaluations/README.md) to select cases, prepare isolated sessions and record evidence against predefined expectations. The offline planner and reporter use only Python's standard library; the existing regression-test command covers their synthetic fixtures. They do not invoke paid agents, grade outputs automatically or establish that a skill improves behavior.

```bash
uv run --locked python scripts/evaluate_skills.py list
```

The existing domain evaluation documents remain the coverage backlog. Expand the structured suite selectively after validating the pilot; keep structural checks, deterministic fixtures and behavioral results distinct.

## License

[MIT](LICENSE). Adapted third-party material and its licenses are listed in [third-party notices](THIRD-PARTY-NOTICES.md).
