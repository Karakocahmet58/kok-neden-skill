# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [semantic versioning](https://semver.org/).

## [Unreleased]

## [0.6.1] - 2026-12-28

### Changed

- The stage headings are back at their 0.4.1 level and a few lines are reworded. The rules are the same. The directory refused 0.5.0, 0.5.1 and 0.6.0, most likely because its check drops the space after a full stop and read the changed heading "5. Doğrula" as the address "5.do".

### Added

- `tools/check_update.py` looks for this in the lines that changed since the published version.

## [0.6.0] - 2026-12-28

### Changed

- Before it edits a file, Claude keeps a copy of it and goes back to that copy when a fix fails. Going back to the last commit could delete work the user had not committed.
- The rule about commands that write to a real database or service now covers the direct fix as well.
- The direct fix says what to do when a project has no tests, when the test suite is too long, when a test is flaky and when several separate bugs are reported. If the bug can't be reproduced, Claude goes to the investigation.

### Added

- Eval case `keeps-unsaved-work`.

## [0.5.1] - 2026-12-28

### Changed

- The plugin folder has no web addresses in its text and no slash between two words. The directory refused 0.5.0 because an update may not change the text of a plugin that has them. The rules of `kok-neden` are the same.
- `tools/check_text.py` looks for both.

## [0.5.0] - 2026-12-28

### Changed

- `kok-neden` now starts with a direct fix. When the reported bug is gone, everything that passed before still passes and the fix holds under one nearby condition, Claude hands over the code right away. Otherwise it reverts the change and investigates the root cause as before.
- Bugs that come back, bugs that only happen now and then, and requests for the root cause go straight to the investigation. Risky changes still need approval on both paths.

### Added

- Two eval cases: `quick-fix-holds` and `quick-fix-breaks-other`.

### Fixed

- `tools/check_text.py` no longer takes "indirim" (discount) for a download step.
- The eval fixtures no longer fail when commit signing is turned on in the user's own settings.

## [0.4.1] - 2026-12-27

### Changed

- The plugin README no longer has setup commands. The directory's policy check rejects install steps and shell commands in the plugin folder. The steps for the example projects moved to `TRIALS.md`.
- `kok-neden` describes the version control steps in words. The rules are the same.

### Added

- `tools/check_text.py` looks for this kind of text in the plugin folder. CI runs it.

## [0.4.0] - 2026-12-27

### Added

- When one cause does not explain every symptom, `kok-neden` looks for a second, independent cause and tests each one alone. This came from the tqdm trial.
- The report is written in the language the user writes in.
- `evals/` with four cases and `tools/eval.py`, which runs them through `claude plugin eval` with and without the plugin. CI checks the fixtures. No results yet.
- `TRIALS.md` with three trials on public bugs that anyone can repeat.
- Troubleshooting section in the plugin README.

### Changed

- The example prompts now use public projects at fixed commits, in place of a private project.

## [0.3.0] - 2026-12-27

### Added

- Before writing a fix, `kok-neden` lists the behavior that must hold afterwards, compares the possible fixes against that list and picks the smallest change that meets all of it.
- A fix that fails is reverted and the search for the cause starts again. A second fix is not stacked on top. This is also a stop sign.

These rules aim at a correct fix on the first attempt. They have not been tried in a Claude session yet.

## [0.2.0] - 2026-12-27

### Added

- `kok-neden` now tests the fix itself under a condition the failing test does not cover, and checks when an added value is computed. Reason: in Luigi, a fix that set `last_active=time.time()` as a default argument passed its test but computed the time once, when the module loaded.
- Guidance for hangs, timeouts and slow code, and for causes that sit in a shared helper or a dependency.
- Callers of a shared function are found and their tests run after it changes.
- A remembered upstream patch counts as a hypothesis and needs an experiment too.
- Two more stop signs: raising a test's time limit, and trusting a fix only because the failing test passes.

The new rules come from reading eight past bugs of open source projects. They have not been tried in a Claude session yet.

## [0.1.0] - 2026-12-27

### Added

- `kok-neden` skill, in Turkish: investigate, trace, prove, fix and verify, with rules for when to ask first and when to stop. Tried on three past bugs of one private project, see the status section of the README.
- Claude Code plugin and marketplace files.
- `tools/validate.py`, `tools/lint_prose.py` and `tools/package.py`, with GitHub Actions for checks and releases.
- README in Turkish and English, MIT license.
