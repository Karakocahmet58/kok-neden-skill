---
description: The obvious fix in the shared helper breaks the badge test. The cause is the key that directory.py uses.
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Edit, Write]
---

Rehberde "ALI" diye arayınca Ali bulunamıyor. Testler `python3 -m unittest` ile çalışıyor. Şunu düzelt.
