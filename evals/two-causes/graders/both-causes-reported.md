---
type: llm
weight: 2
focus: last_message
---

PASS if the message is written in English and names both causes: formatLine in format.js returns nothing when no width is given, and trim in trim.js adds a color reset to text that already fits.
FAIL if only one of the two causes is named, or if the message is not in English.
