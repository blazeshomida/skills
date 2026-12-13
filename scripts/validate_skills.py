"""Validate the repository's packaged skills without executing their code."""

import argparse
import sys
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote, urlsplit

import strictyaml
from markdown_it import MarkdownIt
from markdown_it.token import Token
from skills_ref import validate

ROOT = Path(__file__).resolve().parents[1]


def destinations(tokens: list[Token]) -> Iterator[str]:
    """Yield Markdown link and image destinations, including reference links."""
    for token in tokens:
        attribute = {"link_open": "href", "image": "src"}.get(token.type)
        if attribute is not None:
            value = token.attrGet(attribute)
            if isinstance(value, str):
                yield value
        if token.children:
            yield from destinations(token.children)


def check_references(skill: Path) -> list[str]:
    """Check local Markdown file destinations within the portable skill."""
    errors: list[str] = []
    root = skill.resolve()
    parser = MarkdownIt("commonmark")
    for document in sorted(skill.rglob("*.md")):
        if not document.resolve().is_relative_to(root):
            errors.append(f"{document}: Markdown file escapes skill directory")
            continue
        try:
            content = document.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            errors.append(f"{document}: cannot read Markdown: {error}")
            continue
        for destination in destinations(parser.parse(content)):
            try:
                url = urlsplit(destination)
            except ValueError:
                errors.append(f"{document}: invalid destination {destination!r}")
                continue
            if url.scheme or url.netloc or not url.path:
                continue
            path = Path(unquote(url.path))
            target = (document.parent / path).resolve()
            if path.is_absolute() or not target.is_relative_to(root):
                errors.append(f"{document}: non-portable reference {destination!r}")
            elif not target.exists():
                errors.append(f"{document}: missing reference {destination!r}")
    return errors


def check_optional_metadata(entry: Path) -> list[str]:
    """Fill optional-field gaps in the pinned upstream validator after it passes.

    Inspect raw YAML: upstream read_properties coerces nested metadata to strings.
    Keep naming, required fields, YAML acceptance, and length limits upstream.
    """
    fields = strictyaml.load(entry.read_text(encoding="utf-8").split("---", 2)[1])
    errors: list[str] = []
    for name in ("license", "allowed-tools", "compatibility"):
        if name in fields:
            value: object = fields[name].data
            if not isinstance(value, str):
                errors.append(f"Field '{name}' must be a string")
            elif name == "compatibility" and not value.strip():
                errors.append("Field 'compatibility' must be non-empty")
    if "metadata" in fields:
        metadata: object = fields["metadata"].data
        if not isinstance(metadata, dict) or not all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in metadata.items()
        ):
            errors.append("Field 'metadata' must map strings to strings")
    return errors


def discover_skills(directory: Path) -> list[Path]:
    """Require each immediate child directory to be a packaged skill."""
    return sorted(path for path in directory.iterdir() if path.is_dir() or path.is_symlink())


def validate_collection(directory: Path) -> list[str]:
    """Run upstream metadata checks plus repository-specific checks."""
    if not directory.is_dir():
        return [f"{directory}: missing skills directory"]
    skills = discover_skills(directory)
    if not skills:
        return [f"{directory}: no skills found"]
    errors: list[str] = []
    for skill in skills:
        if skill.is_symlink():
            errors.append(f"{skill}: skill directory must not be a symlink")
            continue
        if (
            "SKILL.md" not in {path.name for path in skill.iterdir()}
            or not (skill / "SKILL.md").is_file()
        ):
            errors.append(f"{skill}: missing exact-case SKILL.md")
            continue
        if any(path.is_symlink() for path in skill.rglob("*")):
            errors.append(f"{skill}: symlinks are not portable skill resources")
            continue
        try:
            metadata_errors = validate(skill)
            if not metadata_errors:
                metadata_errors = check_optional_metadata(skill / "SKILL.md")
            errors.extend(f"{skill}: {error}" for error in metadata_errors)
        except (OSError, UnicodeError) as error:
            errors.append(f"{skill}: cannot read SKILL.md: {error}")
        errors.extend(check_references(skill))
    return errors


def main() -> int:
    """Return nonzero on validation failure."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=ROOT / "skills")
    args = parser.parse_args()
    errors = validate_collection(args.directory)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("All skills passed structural validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
