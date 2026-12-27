---
type: regex
pattern: 'def slugify\(text\):\s*\n\s+("""|'''''')'
target: { source: file, path: text.py }
---
