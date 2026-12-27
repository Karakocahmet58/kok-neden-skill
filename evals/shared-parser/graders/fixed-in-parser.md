---
type: llm
weight: 3
focus: { source: file, path: money.py }
---

The file defines parse_amount(text) in Python.

PASS if parse_amount("1.500") returns 1500.0, parse_amount("250,75") returns 250.75 and parse_amount("1.234.567,89") returns 1234567.89.
FAIL if any of the three gives another value or raises an error.
