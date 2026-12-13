# Skills

A collection of reusable agent skills for software engineering, design, research, and related workflows.

Skills follow the [Agent Skills specification](https://agentskills.io/specification).

## Status

This repository is under development. Existing standards from the legacy standards will be audited and migrated incrementally.

## Structural validation

Validation uses the [Agent Skills reference library](https://github.com/agentskills/agentskills/tree/main/skills-ref) for metadata and naming, plus repository-specific portability checks. Every immediate child directory under `skills/` must contain an exact-case `SKILL.md`; symlinked skill directories and resources are rejected.

Use Python 3.13 (CI) or a compatible Python 3.11+ environment with Git available. From the repository root:

```bash
uv run --no-project --with-requirements requirements-validation.txt python -m unittest discover -s tests -v
uv run --no-project --with-requirements requirements-validation.txt python scripts/validate_skills.py
```

The first installation requires access to GitHub and the Python package index. Direct validation dependencies are pinned; transitive dependencies are not yet locked. GitHub Actions runs both commands (using pip-installed dependencies) for pull requests and pushes to `main`.

The local link checker parses CommonMark links and images in Markdown documents, resolves relative paths from the containing document, and rejects missing or out-of-skill targets. It ignores code examples, external URLs and fragment-only links. References from `SKILL.md` therefore resolve from the skill root.

This is a structural gate, not a security audit or behavioral evaluation. It does not check remote links, anchor existence, raw HTML links, bare paths in prose or code, arbitrary script syntax, dependency completeness inside skills, or host-specific runtime compatibility. Skill code is not executed by the validator.
