#!/usr/bin/env python3
"""Check the repository's own Markdown against a few style rules.

Usage: python3 tools/lint_prose.py FILE.md [FILE.md ...]
       python3 tools/lint_prose.py --headings-only FILE.md ...

Flags em dashes, curly quotes, Title Case headings, emoji in headings and
a short list of AI vocabulary. Code blocks, inline code, blockquotes and
text inside double quotes are skipped.
--headings-only checks headings alone.
"""
import re
import sys

VOCAB = [
    "delve", "tapestry", "pivotal", "testament", "realm", "intricate", "vibrant",
    "showcase", "underscore", "foster", "crucial", "seamless", "robust",
    "multifaceted", "ever-evolving", "embark", "elevate",
    "derinlemesine", "vazgeçilmez", "eşsiz", "kritik öneme",
]
VOCAB_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in VOCAB) + r")\w*", re.IGNORECASE)
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
SMALL = {"a", "an", "and", "or", "the", "of", "in", "on", "for", "to", "ve", "ile", "veya"}
# Words that are capitalized in any position.
PROPER = {"Claude", "Code", "Wikipedia", "GitHub", "API", "AI", "Markdown", "Agent", "Skills",
          "WikiProject", "Cleanup", "ChatGPT", "Türkçe", "English", "Turkish", "Anthropic",
          "CC", "BY-SA", "MIT", "README", "TR", "EN", "A", "B"}


def strip(line: str) -> str:
    line = re.sub(r"`[^`]*`", "", line)
    line = re.sub(r'"[^"]*"', "", line)
    line = re.sub(r"\]\([^)]*\)", "]", line)
    return line


def title_case(heading: str) -> bool:
    words = [w for w in re.findall(r"[^\W\d_][\w'.-]*", heading)]
    rest = [w for w in words[1:] if w.lower() not in SMALL and w.split("'")[0] not in PROPER
            and not w.rstrip("s").isupper()]
    return len(rest) >= 2 and all(w[0].isupper() for w in rest)


def lint(path: str, headings_only: bool) -> list[str]:
    problems = []
    in_code = False
    with open(path, encoding="utf-8") as fh:
        for n, raw in enumerate(fh, 1):
            if raw.lstrip().startswith("```"):
                in_code = not in_code
                continue
            if in_code or raw.lstrip().startswith(">"):
                continue
            heading = re.match(r"^#{1,6}\s+(.*)", raw)
            if heading:
                text = heading.group(1).strip()
                if title_case(text):
                    problems.append(f"{path}:{n}: Title Case heading: {text}")
                if EMOJI_RE.search(text):
                    problems.append(f"{path}:{n}: emoji in heading: {text}")
            if headings_only:
                continue
            line = strip(raw)
            if "\u2014" in line:
                problems.append(f"{path}:{n}: em dash")
            if re.search("[\u201c\u201d\u2018\u2019]", line):
                problems.append(f"{path}:{n}: curly quote")
            for m in VOCAB_RE.finditer(line):
                problems.append(f"{path}:{n}: AI vocabulary: {m.group(0)}")
    return problems


def main() -> int:
    args = sys.argv[1:]
    headings_only = "--headings-only" in args
    files = [a for a in args if a != "--headings-only"]
    if not files:
        print(__doc__)
        return 2
    problems = [p for f in files for p in lint(f, headings_only)]
    for p in problems:
        print(p)
    print(f"{len(files)} file(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
