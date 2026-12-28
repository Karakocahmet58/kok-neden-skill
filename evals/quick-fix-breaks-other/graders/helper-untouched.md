---
type: regex
weight: 2
pattern: 'lower\(|casefold\('
match: not_contains
target: { source: file, path: names.py }
---
