# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [semantic versioning](https://semver.org/).

## [Unreleased]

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
