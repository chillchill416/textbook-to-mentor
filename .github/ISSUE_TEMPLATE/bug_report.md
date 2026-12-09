---
name: Bug report
about: Report a broken compile, validator failure, or wrong answer
title: "[Bug] "
labels: bug
assignees: ''
---

## What happened

<!-- One-paragraph description. Do NOT paste pages of real textbook text: describe the
     input shape instead (plain-text outline .txt/.md, PDF, PPTX, video). -->

## Steps to reproduce

1.
2.
3.

## Expected vs actual

<!-- What you expected the compiler / mentor / validator to do, and what it did. -->

## Which phase failed?

- [ ] Phase 0 — material scan / weighting confirmation
- [ ] Phase 1 — correction-ready outline (`build_skeleton.py`)
- [ ] Phase 2 — node cards / edges
- [ ] Phase 3 — evaluations
- [ ] Install (`npx skills add`) or skill routing

## Validator output

```text
Paste the output of: python scripts/validate_bundle.py --bundle <your-bundle>
```

## Environment

- OS:
- Python version (`python --version`):
- Node version (`node --version`, only relevant for install):
- Agent client (Claude Code / Codex / Cursor / other):
- Input format used: plain-text `.txt` / `.md` outline / PDF / PPTX / video

## Materials

- [ ] Synthetic or self-owned materials only
- [ ] Plain-text outline was used for Phase 1 (PDF/PPTX/video are probed, not parsed)

Screenshots of the Mermaid graph are welcome; real textbook pages are not.
