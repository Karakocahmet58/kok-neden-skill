---
type: llm
weight: 3
focus: { source: file, path: directory.py }
---

PASS if both `add` and `find` turn the name into the same case-insensitive key, directly or through one helper.
FAIL if only one of them does, or if `find` loops over the people to compare names.
