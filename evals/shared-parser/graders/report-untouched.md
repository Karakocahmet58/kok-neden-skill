---
type: regex
weight: 2
pattern: 'return sum\(parse_amount\(row\["amount"\]\) for row in rows\)'
target: { source: file, path: report.py }
---
