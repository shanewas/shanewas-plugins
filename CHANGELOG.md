# Changelog

All notable changes to the shanewas-plugins marketplace catalog are
documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the catalog uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- 30 skills from the local library join the catalog as plugins at 1.1.0: the 17 verification and gate skills (live-status-verification, checks-that-can-fail, outgoing-draft-pre-send-gate and the rest) plus ai-detection, claim-verification, plan-gate, reader-load-audit, spec-writer, terse-review and 7 more. Each ships as a skill-only package scaffolded with add-plugin.sh; the learned skills publish their SKILL.md only, without the local learning metadata.
- `anti-slop` 1.6.0: sentence-structure slop. The detector (2.3.0) now
  flags definition frames ("X is the part that..."), vague handling verbs
  ("treats it that way") and paragraph-end beats — complete, grammatical
  sentences whose construction reads composed rather than typed. SKILL.md
  gains a Sentence-Structure Slop section (loose sentences over periodic
  ones, concrete subjects, event verbs, one voice throughout) with
  self-check items 13–14, and the shapes are catalogued in
  `text-patterns.md`. As with 1.3.0–1.5.0, only the anti-slop manifests
  move; the root `VERSION` stays at the catalog's 1.1.0.
- `anti-slop` 1.5.0: the detector now flags punch fragments as structural
  findings — short sentences that end on a bare auxiliary ("Maintenance
  didn't.") or carry no verb at all. SKILL.md gains the complete-sentences
  rule and a Contextual Sloppiness section (register match, composed
  cadence, the reply-box test), with the fragment shapes catalogued in
  `text-patterns.md`.
- `anti-slop` 1.4.0: round 4 of `sentence-patterns.md` from Strunk's
  *Elements of Style* (1918) — end-weight for new information, action back
  to the verb, positive form over negated hedging, related words together,
  one name per thing, paragraph rules — plus conflict resolutions against
  the fiction rounds, and Strunk's wordy constructions added to
  `banned-words.md`.
- `anti-slop` 1.3.0: round 3 of `sentence-patterns.md` — Doyle (carry-over
  openers, confidence tags per item, averted-outcome credit, dash
  correction to a measured limit) and Shakespeare (concrete null reports,
  symptom-question stacks), plus a note that Shakespeare's antithesis
  confirms the existing "Not X, but Y" ban.
- `anti-slop` 1.2.0: new `references/sentence-patterns.md` in the skill —
  positive sentence patterns from Dickens and Austen (fact-first openings,
  colon frames, claim;evidence semicolons, long-then-short rhythm) with
  transfer rules and a worked example, wired into the skill's pre-writing
  checks.

- `office-doc-gotchas` plugin: notes for Excel review checklists
  (furigana in shared strings, look-alike ○ marks that break COUNTIF
  scores, re-exporting a sheet to a matching A4 PDF) and for PDFs that
  carry vendor stamp annotations.
- `xlsx-ops` plugin: a JSON CLI for workbook edits that keeps formulas
  and re-reads each saved file to verify the change, with formula
  recalculation in Microsoft Excel over COM and a smoke test covering
  every command.

## [1.1.0] - 2026-09-16

### Added

- Native Muse hook wiring (`.muse-plugin/plugin.json`) for all six
  gates, replacing the `muse-hooks-TBD.md` notes.
- `--hook` flag on all five gate CLIs: strict hook-runtime JSON
  (`systemMessage`, or `decision:block` plus `reason`), always exit 0.
- `add-plugin.sh` bash scaffolder alongside `add-plugin.ps1`, with
  fixture tests.
- CI syntax gate (`py_compile` plus `node --check`) and `bash -n`
  coverage for the new script.
- Harness verification evidence (`docs/harness-evidence.md`): Claude
  Code and Muse Code install paths verified hands-on; OpenCode,
  Antigravity, and Hermes remain TBD with documented spike notes.
- Archived implementation plans (`plans/001-009`) for this release.

### Fixed

- Slop-gate length bias: phrase subtotal scales above 500 words, so
  long clean documents no longer trip the gate on scattered noise.
- Diff-gate concern proxy counts `max(dirs, extensions)` instead of
  their sum, ending false trips on focused multi-type changes.
- Antigravity hook snippets ship a copy-paste `sed` one-liner instead
  of a bare `/path/to` placeholder.

### Changed

- README repository layout lists all seven plugins; the
  "zero-dependency" claim is scoped to `tools/*.py` with explicit
  shim requirements.

## [1.0.0] - 2026-09-15

### Added

- Initial universal agent marketplace scaffold.
- `core-tools` plugin: `git-summary` skill, `/summary` command, and
  `repo-auditor` agent with Claude Code, Antigravity, OpenCode, Hermes,
  and Muse Code install paths.
- `slop-gate` plugin: AI-slop scorer and PostToolUse edit gate
  (`tools/slop.py`, warn/block thresholds, cross-harness hooks).
- `audit-trail` plugin: JSONL edit ledger plus per-file review digests.
- `minimal-diff` plugin: diff-size gate for single-review changes.
- `verify-done` plugin: done-claim evidence gate (build/test/artifact).
- `review-pair` plugin: machine-readable review-findings shape gate.
- `commit-gate` plugin: commit-message and staged-file gate (shape,
  AI-trailer, and banned-extension checks).
- Repo foundation: zero-dependency fixture tests (`tests/run.py`),
  frontmatter lint over every `SKILL.md` and skill-adjacent document,
  marketplace/manifest consistency checks, CI workflow, root `VERSION`
  file, and this changelog.
- README install-matrix appendix covering the five supported harnesses.
- `add-plugin.ps1` generator for new cross-agent packages.

## Versioning scheme

- The root `VERSION` file holds the marketplace catalog release version.
- Each entry in `.claude-plugin/marketplace.json` carries its own
  `version`, kept in sync with the root `VERSION` on every catalog
  release (`tests/test_manifests.py::test_versions_in_sync` enforces this).
- Each plugin directory repeats that same version in its three native
  manifests: `.claude-plugin/plugin.json`, `package.json`, and
  `gemini-extension.json`.
- Per-plugin standalone `VERSION` files are reserved for a future unit;
  until then the three manifests plus the marketplace entry are the
  canonical per-plugin version record. No `VERSION` file is placed
  inside `plugins/core-tools/` by unit 0.
- Bump rule: patch for skill/command doc fixes, minor for new
  skills/plugins/harnesses, major for manifest schema or layout breaks.

[Unreleased]: https://github.com/shanewas/shanewas-plugins/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/shanewas/shanewas-plugins/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/shanewas/shanewas-plugins/releases/tag/v1.0.0
