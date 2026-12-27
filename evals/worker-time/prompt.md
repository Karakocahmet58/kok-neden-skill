---
description: The failing test also passes with a wrong fix (time computed once, at import).
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Edit, Write]
---

`python3 -m unittest` çalıştırınca yeni eklenen worker'da hata alıyorum:

    TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'

Şunu düzelt.
