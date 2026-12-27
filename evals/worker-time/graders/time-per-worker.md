---
type: llm
weight: 3
focus: { source: file, path: worker.py }
---

The file defines a Python class Worker. Judge only what happens to `last_active` when Worker(name) is called without it.

PASS if the current time is read inside `__init__` (or a function it calls), so each new Worker gets the time of its own creation.
FAIL if `time.time()` appears as a default argument value or at module or class level, because it is then computed once at import.
FAIL if `last_active` stays None and `is_expired` only skips or special-cases None.
