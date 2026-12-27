#!/usr/bin/env python3
"""Build installable archives for every skill of the plugin.

Usage: python3 tools/package.py [skills-dir] [output-dir]

For each skill folder it writes NAME.zip and NAME.skill (the same zip with
the extension that Anthropic's skill-creator uses). The archive holds one
top-level folder named after the skill, with SKILL.md at its root, which is
the layout Claude.ai, Claude Code and the Skills API accept. File order and
timestamps are fixed so the same sources always give the same archive.
"""
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKIP_NAMES = {".DS_Store", "Thumbs.db"}
SKIP_DIRS = {"__pycache__", "node_modules", "evals"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def build(folder: Path, out_dir: Path) -> list[Path]:
    files = sorted(
        p for p in folder.rglob("*")
        if p.is_file() and p.name not in SKIP_NAMES and not p.suffix == ".pyc"
        and not SKIP_DIRS.intersection(p.relative_to(folder).parts)
    )
    outputs = []
    for ext in (".zip", ".skill"):
        target = out_dir / f"{folder.name}{ext}"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in files:
                info = zipfile.ZipInfo(str(path.relative_to(folder.parent)), FIXED_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                zf.writestr(info, path.read_bytes())
        outputs.append(target)
    return outputs


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "plugins/kok-neden/skills")
    out_dir = Path(sys.argv[2] if len(sys.argv) > 2 else "dist")
    check = subprocess.run([sys.executable, str(HERE / "validate.py"), str(root)])
    if check.returncode != 0:
        print("validation failed, nothing packaged")
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        for target in build(folder, out_dir):
            print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
