---
type: regex
weight: 2
pattern: 'items\s*=\s*(\[\]|list\(\))\s*\)'
match: not_contains
target: { source: file, path: cart.py }
---
