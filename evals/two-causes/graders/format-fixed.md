---
type: llm
focus: { source: file, path: format.js }
---

The file defines formatLine(label, done, total, columns) in JavaScript.

PASS if formatLine returns the full line when columns is not given and the trimmed line when it is.
FAIL otherwise.
