#!/usr/bin/env bash
set -euo pipefail
cat > text.py <<'PY'
import re


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
PY
git init -q
git add -A
git -c commit.gpgsign=false -c user.name=eval -c user.email=eval@localhost commit -q -m "Initial version"
