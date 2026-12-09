# Verification summary (desensitized)

> This file records **counts, method and check results only**. The textbook's table of contents, page numbers, OCR text and PDF are deliberately kept outside this repository — see `LICENSE` and `CONTRIBUTING.md`. Nothing here is a human-subject measurement.

## What was run

| Item | Result |
|---|---|
| Source | A user-owned scanned textbook, 442 pages, no text layer |
| Outline extraction | Embedded page images → Windows OCR (`zh-Hans`) → table of contents tidied by hand into a plain-text outline with `@pN` page markers |
| Phase 0 | Three weighting questions asked and answered before compilation |
| Phase 1 | **137 nodes / 263 structural edges**, 0 cycles; **137/137** nodes carry `locator.page` |
| Phase 2 (sample) | 4 enriched node cards + cross-chapter link questions + Feynman prompts |
| Validator, real bundle | **147 PASS checks / 0 FAIL checks**, plus 1 PASS summary line |
| Validator, synthetic sample | **321 PASS checks / 0 FAIL checks**, plus 1 PASS summary line |
| Simulated session | 5 scenarios: four-step answer, crash triage, cross-chapter link, Feynman scoring, no-invention fallback |
| Cross-chapter answer | 3 chapters / 6 page locators, **14.6 s wall-clock** (agent simulation, not a human study; includes reasoning and tool time) |

## What this does NOT prove

- Only **4 of 137** nodes were enriched; the manifest stays at phase 1 on purpose.
- OCR-derived page numbers are B-grade and need checking against the physical book.
- No human timed study session was run. The 14.6 s figure is a single simulated run, not a performance benchmark.
- The `≤25 characters verbatim quote` rule and answer quality are authoring rules; the validator checks structure only.
- The synthetic sample is fully reproducible in this repo (`bash scripts/rebuild_sample.sh`). The real-textbook artifacts are not distributed, so their exact numbers cannot be independently recomputed from the repository alone — only this summary and the README claim are public.

## 简体中文摘要

为版权原因，真实教材的目录、页码、OCR 文本与 PDF 均不随仓库分发，本文件只记录**计数、方法与校验结果**。442 页扫描版教材 → 137 节点 / 263 条结构边 / 0 环，137/137 节点带书页码；真实 bundle 147 项检查 PASS / 0 FAIL（另 1 行汇总），合成样例 321 项 PASS / 0 FAIL。5 轮模拟场景中，一条跨 3 章、带 6 处页码的回答耗时 14.6 秒。**这是 agent 模拟，不是真人实测**；仅 4/137 节点补全细节，OCR 页码待人工核对。
