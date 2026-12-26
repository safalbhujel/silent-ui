"""Check the portable frontmatter and bundled Markdown for Silent UI."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_REFERENCES = {
    "decision-rules.md",
    "anti-patterns.md",
    "context-guide.md",
    "examples.md",
    "audit-protocol.md",
}
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LINK = re.compile(r"(?<!\\)\[[^\]\n]+\]\(\s*(<[^>\n]+>|[^\s)]+)")
REFERENCE_LINK = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(<[^>]+>|[^\s]+)", re.MULTILINE)
PLACEHOLDER = re.compile(r"\b(?:TODO|FIXME|TBD)\b|\[(?:fill in|insert here|placeholder)\]", re.IGNORECASE)
SINGLE_QUOTED = re.compile(r"'(?:[^']|'')*'")


def markdown_prose(content: str) -> str:
    """Remove fenced code from the Markdown subset used in this repository."""
    fence = None
    prose = []
    for line in content.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
        else:
            prose.append(line)
    return "\n".join(prose)


def parse_metadata(content: str) -> tuple[dict[str, str], list[str]]:
    """Read flat YAML scalars used by this skill, rather than general YAML."""
    lines = content.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return {}, ["SKILL.md needs opening and closing YAML frontmatter delimiters"]
    end = lines.index("---", 1)
    fields = {}
    errors = []
    for line in lines[1:end]:
        match = re.fullmatch(r"(name|description|license):[ \t]+(.+)", line)
        if not match:
            errors.append(f"Unsupported frontmatter entry: {line!r}")
            continue
        key, value = match.groups()
        if key in fields:
            errors.append(f"Duplicate metadata field: {key}")
            continue
        value = value.strip()
        if value.startswith('"'):
            try:
                value = json.loads(value)
            except ValueError:
                errors.append(f"Invalid quoted value for {key}")
                continue
        elif SINGLE_QUOTED.fullmatch(value):
            value = value[1:-1].replace("''", "'")
        elif (
            value.startswith(("'", "[", "{", "|", ">", "#", "&", "*", "!", "@", "`", "%"))
            or ": " in value
            or " #" in value
        ):
            errors.append(f"Expected a single plain or quoted value for {key}")
            continue
        fields[key] = value
    if not "\n".join(lines[end + 1 :]).strip():
        errors.append("SKILL.md has no instructions after frontmatter")
    return fields, errors


def read_text(path: Path, errors: list[str]) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        errors.append(f"Missing or unreadable file: {path.name}")
        return ""
    if not text.strip():
        errors.append(f"Empty file: {path.name}")
    return text


def markdown_destinations(content: str) -> list[str]:
    prose = markdown_prose(content)
    return [destination.strip("<>") for destination in LINK.findall(prose) + REFERENCE_LINK.findall(prose)]


def local_links(path: Path, content: str, root: Path) -> list[str]:
    errors = []
    for destination in markdown_destinations(content):
        try:
            url = urlsplit(destination)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (path.parent / unquote(url.path)).resolve()
        except (OSError, ValueError):
            errors.append(f"Invalid local link in {path.name}: {destination}")
            continue
        if not target.is_relative_to(root) or not target.exists():
            errors.append(f"Unresolved or out-of-package link in {path.name}: {destination}")
    return errors


def validate(directory: Path) -> list[str]:
    root = directory.resolve()
    if not root.is_dir():
        return [f"Skill directory does not exist: {directory}"]
    errors = []
    entry = root / "SKILL.md"
    content = read_text(entry, errors)
    if not content:
        return errors
    fields, metadata_errors = parse_metadata(content)
    errors.extend(metadata_errors)
    name = fields.get("name", "")
    if len(name) > 64 or not NAME.fullmatch(name):
        errors.append("Invalid skill name")
    elif name != root.name:
        errors.append("Skill name must match its directory")
    if not 1 <= len(fields.get("description", "").strip()) <= 1024:
        errors.append("Description must be 1 to 1024 characters")
    if fields.get("license") != "MIT":
        errors.append("Expected the MIT license identifier")
    read_text(root / "LICENSE", errors)

    routes = {
        destination.split("#", 1)[0].removeprefix("./")
        for destination in markdown_destinations(content)
    }
    for path in sorted((root / "references" / name for name in REQUIRED_REFERENCES)):
        source = read_text(path, errors)
        if source and f"references/{path.name}" not in routes:
            errors.append(f"Missing reference route in SKILL.md: {path.name}")

    for path in sorted(root.rglob("*.md")):
        source = content if path == entry else read_text(path, errors)
        if PLACEHOLDER.search(markdown_prose(source)):
            errors.append(f"Unfinished placeholder in {path.name}")
        errors.extend(local_links(path, source, root))
    return list(dict.fromkeys(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=ROOT / "skills" / "silent-ui")
    errors = validate(parser.parse_args().directory)
    for error in errors:
        print(f"ERROR {error}")
    if not errors:
        print("Silent UI package checks passed.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
