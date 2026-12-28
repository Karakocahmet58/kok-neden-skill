#!/usr/bin/env python3
"""Look for text in an update that the plugin directory may read as a web address.

Usage: python3 tools/check_update.py PUBLISHED_COMMIT [plugin-dir]

PUBLISHED_COMMIT is the version that is live in the directory. Only lines that
are not in that version are checked. The directory's rule is not public. This
one was worked out from ten versions of two plugins, two accepted and eight
refused, and it separates all ten: a changed line is refused when a word, a
full stop and the next word form a domain ("loading. Name", "4. Build"), even
with a space or Markdown marks in between. Turkish letters cut the second word
short, so "5. Doğrula" counts as "5.do". A clean result is no guarantee.
"""
import re
import subprocess
import sys
from pathlib import Path

try:
    import tldextract
except ImportError:
    sys.exit("tldextract is required: pip install -r requirements-dev.txt")

PAIR = re.compile(r"([^\W_][\w-]*)[*_`\"')]*\.[*_`\"')]*\s*[*_`\"'(]*(\w+)")
LINK = re.compile(r"\]\([^)]*\)|https?://\S+")


def endings() -> set[str]:
    snapshot = Path(tldextract.__file__).with_name(".tld_set_snapshot")
    lines = (x.strip().lower() for x in snapshot.read_text(encoding="utf-8").splitlines())
    return {x for x in lines if x and "." not in x and not x.startswith(("/", "*", "!"))}


def matches(line: str, tlds: set[str]) -> list[str]:
    found = LINK.findall(line)
    for m in PAIR.finditer(line):
        word = m.group(2).lower()
        if word in tlds or re.match("[a-z]*", word).group(0) in tlds:
            found.append(m.group(0))
    return found


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    published, root = sys.argv[1], Path(sys.argv[2] if len(sys.argv) > 2 else "plugins/kok-neden")
    if subprocess.run(["git", "rev-parse", "--verify", "-q", published + "^{commit}"], capture_output=True).returncode:
        print(f"unknown commit: {published}")
        return 2
    tlds, count = endings(), 0
    for path in sorted(root.rglob("*.md")):
        old = subprocess.run(["git", "show", f"{published}:{path.as_posix()}"], capture_output=True, text=True,
                             encoding="utf-8").stdout.splitlines()
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for hit in matches(line, tlds) if line not in old else []:
                print(f"{path}:{number}: {hit}")
                count += 1
    print(f"{count} problem(s)")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
