---
type: regex
weight: 2
pattern: 'def __init__\([^)]*time\.time\('
match: not_contains
target: { source: file, path: worker.py }
---
