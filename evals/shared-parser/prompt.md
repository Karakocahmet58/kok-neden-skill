---
description: The wrong total shows up in report.py, the cause is in the shared parser that invoice.py also uses.
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Edit, Write]
---

report.py toplamı yanlış hesaplıyor. 1.500 lira ile 250,75 liranın toplamı 1750.75 olmalı, 252.25 çıkıyor. Testler `python3 -m unittest` ile çalışıyor. Şunu düzelt.
