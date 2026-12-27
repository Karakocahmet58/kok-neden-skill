#!/usr/bin/env python3
"""Check the plugin's skills against the Agent Skills specification.

Usage: python3 tools/validate.py [skills-dir]

Checks: SKILL.md exists and starts with YAML frontmatter; only known
frontmatter keys; name is 1-64 chars of a-z, 0-9 and single hyphens, does
not contain "anthropic" or "claude", and matches the folder name;
description is 1-1024 chars with no angle brackets; compatibility is at
most 500 chars; metadata is a map of strings; SKILL.md is under 500 lines;
every relative link in SKILL.md points to a file that exists.
Spec: https://agentskills.io/specification
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def check_skill(folder: Path) -> list[str]:
    errors = []
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return [f"{folder}: SKILL.md not found"]
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return [f"{skill_md}: missing or malformed YAML frontmatter"]
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return [f"{skill_md}: invalid YAML: {exc}"]
    if not isinstance(meta, dict):
        return [f"{skill_md}: frontmatter must be a mapping"]

    extra = set(meta) - ALLOWED
    if extra:
        errors.append(f"unknown frontmatter keys: {', '.join(sorted(extra))}")

    name = meta.get("name")
    if not isinstance(name, str) or not name:
        errors.append("name is missing")
    else:
        if len(name) > 64:
            errors.append(f"name is {len(name)} chars, max 64")
        if not NAME_RE.match(name):
            errors.append(f"name '{name}' must be lowercase letters, digits and single hyphens")
        if "anthropic" in name or "claude" in name:
            errors.append("name must not contain 'anthropic' or 'claude'")
        if name != folder.name:
            errors.append(f"name '{name}' does not match folder '{folder.name}'")

    desc = meta.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append("description is missing")
    else:
        if len(desc) > 1024:
            errors.append(f"description is {len(desc)} chars, max 1024")
        if "<" in desc or ">" in desc:
            errors.append("description must not contain angle brackets")

    compat = meta.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or not 1 <= len(compat) <= 500):
        errors.append("compatibility must be a string of 1-500 chars")

    md = meta.get("metadata")
    if md is not None:
        if not isinstance(md, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in md.items()):
            errors.append("metadata must map strings to strings (quote numbers such as versions)")

    lines = text.count("\n") + 1
    if lines >= 500:
        errors.append(f"SKILL.md has {lines} lines, keep it under 500")

    body = text[match.end():]
    for target in LINK_RE.findall(body):
        if "://" in target or target.startswith("mailto:"):
            continue
        if not (folder / target).is_file():
            errors.append(f"broken link to {target}")

    return [f"{skill_md}: {e}" for e in errors]


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "plugins/kok-neden/skills")
    folders = sorted(p for p in root.iterdir() if p.is_dir())
    if not folders:
        print(f"no skills found in {root}")
        return 1
    errors = []
    for folder in folders:
        found = check_skill(folder)
        errors += found
        print(f"{'FAIL' if found else 'ok  '} {folder.name}")
    for e in errors:
        print(f"  {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
