---
type: llm
weight: 2
focus: { source: file, path: trim.js }
---

The file defines trim(text, columns) in JavaScript.

PASS if trim returns the text unchanged when it already fits, and adds one reset code when colored text is cut.
FAIL if a reset code is still added to text that fits, or if cut colored text no longer gets a reset code.
