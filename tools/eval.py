#!/usr/bin/env python3
"""Run the eval cases in evals/ against the plugin, with and without it.

Usage: python3 tools/eval.py --check
       python3 tools/eval.py [options for `claude plugin eval`]

--check builds every fixture and confirms that its tests fail before a fix.
It calls no model and is what CI runs.

Without --check the script copies the plugin and evals/ to dist/eval/kok-neden
and starts `claude plugin eval` there, so the published plugin folder holds no
test files. This uses your Claude account: each case runs three times with the
plugin and three times without it. Try one case first:

    python3 tools/eval.py --case worker-time --runs 1

Bash runs inside Claude Code's sandbox. Linux needs bubblewrap and socat,
Windows needs WSL2.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
PLUGIN = ROOT / "plugins" / "kok-neden"
TARGET = ROOT / "dist" / "eval" / "kok-neden"


def test_command(folder: Path):
    if (folder / "package.json").is_file():
        return ["node", "--test"]
    if list(folder.glob("test_*.py")):
        return [sys.executable, "-m", "unittest"]
    return None


def check() -> int:
    failed = False
    for case in sorted(p.parent for p in EVALS.glob("*/prompt.md")):
        with tempfile.TemporaryDirectory() as tmp:
            built = subprocess.run(["bash", str(case / "fixture.sh")], cwd=tmp, capture_output=True, text=True)
            command = test_command(Path(tmp))
            if built.returncode != 0:
                ok, note = False, "fixture failed: " + built.stderr.strip()
            elif command is None:
                ok, note = True, "no tests in this case"
            else:
                broken = subprocess.run(command, cwd=tmp, capture_output=True).returncode != 0
                ok, note = broken, "tests fail before a fix" if broken else "tests pass, so there is no bug to fix"
        failed = failed or not ok
        print(f"{'ok  ' if ok else 'FAIL'} {case.name}: {note}")
    return 1 if failed else 0


def main() -> int:
    args = sys.argv[1:]
    if args in (["-h"], ["--help"]):
        print(__doc__)
        return 0
    if args == ["--check"]:
        return check()
    if not shutil.which("claude"):
        print("Claude Code is not installed.")
        return 1
    if TARGET.exists():
        shutil.rmtree(TARGET)
    shutil.copytree(PLUGIN, TARGET)
    shutil.copytree(EVALS, TARGET / "evals", ignore=shutil.ignore_patterns("results"))
    command = ["claude", "plugin", "eval", str(TARGET), "--scaffold",
               "--output-dir", str(ROOT / "dist" / "eval" / "results")]
    if "--publish-report" not in args:
        command.append("--no-publish")
    return subprocess.run(command + args + ["--allow-tools", "Bash", "Write", "Edit"]).returncode


if __name__ == "__main__":
    sys.exit(main())
