# Contributing

Thanks for helping. This project has one hard constraint: **never commit real textbook text, slides, or lecture notes**. All demos are synthetic and labelled as such (see the NOTICE in `LICENSE`).

## Reporting a bug

Open an issue with the bug-report template. Include the validator output from
`python scripts/validate_bundle.py --bundle <path>`, your Python / Node / agent versions,
and which phase failed. Do **not** paste pages of real textbook text — describe the shape
of the input instead (outline `.txt` / `.md`, PDF, PPTX, video).

## Adding a subject demo: five steps

1. **Create the subject folder.** Add `examples/<subject>/materials/` with a plain-text
   outline (`.txt` / `.md`) and any supplemental slide outline. The **first line of every
   material file must be** `<!-- 合成演示素材（非真实教材，仅用于演示） -->`. Use an HTML
   comment, not `#`: the outline parser treats `#` lines as knowledge nodes, but skips
   HTML comments. Use `templates/outline.txt` as the format reference.
2. **Confirm weighting in writing.** Copy `examples/sample-source/phase0-answers.json`
   into your subject folder, fill the three answers and the roles, and keep
   `"_note": "演示用模拟用户回答，非真实用户确认"`.
3. **Build the skeleton with the script.** Adapt `scripts/rebuild_sample.sh` to your
   subject paths and run it. It regenerates `.build/skeleton.json` and the Mermaid
   outline graph, and runs the validator. **Never hand-write node ids**: ids are
   derived from titles (10-hex slug), so copy them from `skeleton.json`.
4. **Author the Phase 2–3 files.** Put node cards in `examples/<subject>/source/nodes/`
   using `templates/node.md`; also write `syllabus.md`, `evaluations/link-questions.md`,
   `evaluations/feynman-prompts.md`, `evaluations/mastery.json` and a
   `BUILD_MANIFEST.json` with `"synthetic": true` and `pipeline.current_phase: "2"`.
   Follow `SKILL.md` → "编译器操作清单" for the exact field rules.
5. **Rebuild, validate, open a PR.** Run your rebuild script and then
   `python scripts/validate_bundle.py --bundle examples/<subject>/bundle`. In the PR,
   list the files added, paste the validator output, and confirm the materials are
   synthetic and labelled.

## Hard rules

- Synthetic demo materials only; no real textbook excerpts in node cards or `relation_evidence`.
- Verbatim quotation **≤25 characters in total per node** (all `relation_evidence`
  combined); `one_liner` must be original. The validator does not enforce this — authors do.
- Every edge needs either `relation_evidence` (quoted causal sentence + locator) or
  `relation_inferred: true`. A page number alone is not evidence.
- Locators use the real format: page / slide / outline line / timestamp, and
  `locator.source` must point to a file that exists.
- Tests for existing scripts: `bash scripts/rebuild_sample.sh` must finish with
  `PASS` before a PR is merged.

## Setup

- Python 3.8+ (scripts use only the standard library)
- Optional `pypdf` / `python-pptx` for PDF/PPTX probing
- Node.js 22.20+ only if you test `npx skills add`
- `bash` (Git Bash on Windows); `.gitattributes` keeps `*.sh` on LF endings

## 快速中文版

禁止提交真实教材原文；所有 demo 必须合成且首行标注。新增学科按上面五步走：建
`examples/<学科>/materials/` → 写 phase0 回答 → 用脚本生成骨架（id 从骨架抄，别手写）→
按 `templates/node.md` 写节点卡与评测集 → 重建并跑校验器再提 PR。逐字引用每节点合计
≤25 字，`one_liner` 必须原创，靠作者自觉遵守。
