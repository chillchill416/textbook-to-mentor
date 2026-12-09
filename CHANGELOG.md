# Changelog

All notable changes to this project are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); version numbers follow
`SKILL.md` metadata (`textbook-to-mentor.version`).

## [Unreleased]

## [0.2.0] - 2026-12-09

### Added
- Real-textbook trial: 442-page scanned textbook → 137 nodes / 263 structural edges;
  desensitized counts and method in `VERIFICATION.md` (no table of contents distributed).
- Scanned-PDF detection (`needs_ocr`, `manual_outline_required`, `text_layer_chars`,
  `text_layer_sample_pages`) and `@pN` page markers in outlines.
- Batch card writing: a phase 1 bundle with only a few cards passes the validator;
  full card coverage is enforced only at phase 2/3.

### Changed
- Default exam scope: the whole book is examinable unless the user says otherwise —
  but the scope question is still asked every time.
- Material weighting docs tell scanned-PDF users they can type the table of contents
  by hand; no OCR dependency ships with the project.
- Example cards describe the "limit → derivative → integral" path as a **teaching**
  sequence, not a strict logical dependency.

### Fixed
- The starting node may have an empty `prerequisites` list when the card declares
  `starting_point: true` and explains it; no invented prerequisite edge needed.
- `non_empty([])` and `non_empty({})` now return false instead of passing required fields.
- Scanned-PDF detection samples mid-book pages too, so a text PDF with a cover-only
  first six pages is no longer misclassified.
- `@pN` accepts `@P1` and `@p 1`; duplicate headings are rejected so title-derived ids
  cannot silently move to a different concept.
- Sample bundle's `SKILL.md` regenerated; path leakage and stale "real textbooks untested"
  claims removed from shipped docs.

### Documentation & tooling
- Explicit compiler checklist for Phase 2–3 (in-conversation by the LLM), in `SKILL.md`,
  both READMEs and `references/compilation-pipeline.md`.
- 5-step Quickstart, dependency table and offline "Phase 0–1 only" note in both READMEs.
- Governance minimum set: `CONTRIBUTING.md`, this changelog, bug-report issue template
  and a `validate` GitHub Actions workflow.
- NOTICE exception in `LICENSE` carving out user teaching materials and compiled excerpts.

### Changed
- Node ids derived from titles (10-hex slug) instead of sequential `nNNN`.
- Input wording corrected: scripts extract plain-text outlines only; PDF/PPTX/video are probed, not parsed.
- "`≤30 秒`" replaced with "synthetic stress sample <1s (252 nodes); real textbooks untested" (historical 0.1.0 status, superseded in 0.2.0).
- Traceability wording: "page number" → "locator (page / slide / outline line / timestamp)".
- Competitor version cited as verifiable: README badge self-labels v0.4, latest release v0.2.0.
- Source labels moved from "dependency graph" to "Phase 1 correctable outline graph".
- Install commands now use the real GitHub owner `chillchill416` (no placeholder).

### Fixed
- Sample bundle: source locators point to real files; exam evidence cites only the
  authoritative material. Reproduce with
  `bash scripts/rebuild_sample.sh && python scripts/validate_bundle.py --bundle examples/sample-bundle`.

## [0.1.0] - 2026-12-08

### Added
- `SKILL.md` unified entry with three internal roles (compiler / mentor / crash coach).
- Four reference protocols: material weighting, compilation pipeline, node schema, answer protocol.
- Three scripts: `scan_materials.py`, `build_skeleton.py`, `validate_bundle.py`.
- Templates for manifest / node / assessment / outline / syllabus.
- Synthetic microeconomics sample bundle with Mermaid outline graph and evaluation set.
- MIT `LICENSE`.

## Planned — v0.3

- Three **synthetic** subject demos (microeconomics / statistics / data structures) with
  explicit synthetic labels.
- Publish the repo under `chillchill416/textbook-to-mentor` and submit to skills.sh.

## Planned — v1.0

- Merge multiple textbooks in one subject and surface conflicts explicitly.
