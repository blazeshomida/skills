"""Validate the repository's packaged skills without executing their code."""

import argparse
import json
import sys
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote, urlsplit

import strictyaml
from markdown_it import MarkdownIt
from markdown_it.token import Token
from skills_ref.errors import ParseError
from skills_ref.parser import parse_frontmatter
from skills_ref.validator import validate_metadata

ROOT = Path(__file__).resolve().parents[1]

# Host fields accepted beyond the Agent Skills specification, each with its
# permitted literal values. Keep the list explicit: an unknown field is still an
# error, so a typo cannot pass silently. Hosts that do not recognize a field may
# ignore or reject it; see skill-development for when to use each one.
HOST_EXTENSION_FIELDS: dict[str, tuple[str, ...]] = {
    # Claude Code: keep the skill out of model context until the user runs /name.
    "disable-model-invocation": ("true", "false"),
}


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


def check_frontmatter(skill: Path) -> list[str]:
    """Run the pinned upstream metadata checks, minus allow-listed host fields.

    Upstream rejects every field outside the specification, so remove only the
    fields in HOST_EXTENSION_FIELDS before calling it; check_optional_metadata
    then checks their values.
    """
    try:
        metadata, _ = parse_frontmatter((skill / "SKILL.md").read_text(encoding="utf-8"))
    except ParseError as error:
        return [str(error)]
    for name in HOST_EXTENSION_FIELDS:
        metadata.pop(name, None)
    return validate_metadata(metadata, skill)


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
    for name, allowed in HOST_EXTENSION_FIELDS.items():
        if name in fields and fields[name].data not in allowed:
            errors.append(f"Field '{name}' must be one of: {', '.join(allowed)}")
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
            metadata_errors = check_frontmatter(skill)
            if not metadata_errors:
                metadata_errors = check_optional_metadata(skill / "SKILL.md")
            errors.extend(f"{skill}: {error}" for error in metadata_errors)
        except (OSError, UnicodeError) as error:
            errors.append(f"{skill}: cannot read SKILL.md: {error}")
        errors.extend(check_references(skill))
    return errors


def read_json_object(path: Path) -> tuple[dict[str, object], list[str]]:
    """Read a JSON object, reporting unreadable or non-object content."""
    try:
        data: object = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        return {}, [f"{path}: cannot read JSON: {error}"]
    if not isinstance(data, dict):
        return {}, [f"{path}: must contain a JSON object"]
    return data, []


def validate_marketplace(root: Path) -> list[str]:
    """Check the optional Claude Code plugin marketplace manifests.

    Cover only what installation needs: parseable manifests, unique plugin names,
    local sources inside the repository, and a skills directory per plugin. Leave
    the host's own schema validation to the host (`claude plugin validate`).
    """
    manifest = root / ".claude-plugin" / "marketplace.json"
    if not manifest.exists():
        return []
    data, errors = read_json_object(manifest)
    if errors:
        return errors
    for field in ("name", "owner", "plugins"):
        if field not in data:
            errors.append(f"{manifest}: missing '{field}'")
    owner = data.get("owner")
    if "owner" in data and not (isinstance(owner, dict) and owner.get("name")):
        errors.append(f"{manifest}: 'owner' must be an object with a name")
    plugins = data.get("plugins")
    if "plugins" in data and not (isinstance(plugins, list) and plugins):
        errors.append(f"{manifest}: 'plugins' must be a nonempty list")
        return errors
    names: set[object] = set()
    for entry in plugins if isinstance(plugins, list) else []:
        if not isinstance(entry, dict) or not isinstance(entry.get("name"), str):
            errors.append(f"{manifest}: each plugin needs a string name")
            continue
        name = entry["name"]
        if name in names:
            errors.append(f"{manifest}: duplicate plugin {name!r}")
        names.add(name)
        source = entry.get("source")
        if not isinstance(source, str) or not source.startswith("./"):
            errors.append(f"{manifest}: plugin {name!r} needs a local './' source")
            continue
        plugin = (root / source).resolve()
        if not plugin.is_relative_to(root.resolve()) or not plugin.is_dir():
            errors.append(f"{manifest}: plugin {name!r} source {source!r} is not a directory in the repository")
            continue
        if not (plugin / "skills").is_dir():
            errors.append(f"{manifest}: plugin {name!r} has no skills directory")
        plugin_manifest = plugin / ".claude-plugin" / "plugin.json"
        if plugin_manifest.exists():
            details, read_errors = read_json_object(plugin_manifest)
            errors.extend(read_errors)
            if not read_errors and details.get("name") != name:
                errors.append(f"{plugin_manifest}: name must match marketplace entry {name!r}")
    return errors


def main() -> int:
    """Return nonzero on validation failure."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=ROOT / "skills")
    args = parser.parse_args()
    errors = validate_collection(args.directory)
    if args.directory == ROOT / "skills":
        errors.extend(validate_marketplace(ROOT))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("All skills passed structural validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
