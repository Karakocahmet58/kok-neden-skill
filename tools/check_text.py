#!/usr/bin/env python3
"""Look for text that the plugin directory's policy check rejects.

Usage: python3 tools/check_text.py [plugin-dir]

On 27 December 2026 the directory rejected version 0.4.0 because the plugin
README had install steps. Its report says the check matches words in every
file of the plugin folder: install and download steps, shell commands, package
manager names, shell variables, settings and agent file names, hook names,
Claude Code options, character codes, dotted code that looks like an address,
and links that are not plain [text](target). This script covers those from the
report's wording. The directory's own list is not public, so a clean result
here is no guarantee.
"""
import re
import sys
from pathlib import Path

RULES = {
    "install or download step": r"\b(?:re|un)?install\w*|\bdownload\w*|\bkurulum\w*|\bindir(?!im)\w*|\bgit clone\b",
    "shell command": r"\b(?:git|gh|curl|wget|bash|sh|sudo|chmod|cd|rm|mkdir|cp|python3?|node|docker)\s+[-\w./~]*[a-z]\w*(?=[\s`]|$)",
    "package manager": r"\b(?:npm|npx|pnpm|yarn|bunx?|pip3?|pipx|uvx?|brew|apt(?:-get)?|cargo|gem)\b",
    "code block": r"^\s*```",
    "shell variable": r"\$\{?[A-Za-z_]\w*",
    "settings or agent file": r"\.mcp\.json|\.env\b|\.npmrc|settings\.json|CLAUDE\.md|AGENTS\.md|\.claude\b",
    "hook name": r"\b(?:SessionStart|SessionEnd|PreToolUse|PostToolUse|UserPromptSubmit|SubagentStop|PreCompact)\b",
    "command line option": r"(?<![\w-])--[a-z][\w-]+",
    "Claude Code command": r"(?<![\w/.:)])/(?:plugin|reload-plugins|mcp|config)\b",
    "character code": r"&#?\w+;",
    "dotted code": r"(?<![\w/.@-])(?:this|self|window|document|process|os|sys)\.\w+",
    "web address": r"https?://|\bwww\.",
    "words joined by a slash": r"(?<![\w/.:-])[^\W\d]+/[^\W\d]+",
    "link that is not plain": r"\]\((?:[^)\s]*[^\x00-\x7F][^)]*|[^)]*\s[^)]*)\)",
}


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "plugins/kok-neden")
    found = 0
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p.suffix in {".md", ".json", ".txt", ""}):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for name, pattern in RULES.items():
                if name == "web address" and path.name == "plugin.json":
                    continue  # homepage and repository have to be addresses
                if name == "words joined by a slash" and path.name.startswith("LICENSE"):
                    continue
                for match in re.finditer(pattern, line):
                    print(f"{path}:{number}: {name}: {match.group(0).strip()}")
                    found += 1
    print(f"{found} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
