<p align="center">
  <b>English</b> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<div align="center">

# textbook-to-mentor

### Exam prep: stop "reading it" — start being able to say it

> **The problem it solves:** the exam is days away and the textbook is hundreds of pages. You read it, close it, and can't say anything back — and you're guessing which chapters actually matter.
>
> This skill compiles a textbook / slide outline into an **exam-ready mentor**. Two moves:
> **① Cut the backbone** — split the whole book into must-learn / catch-up / skippable by prerequisite structure, so you can cover the main line in days.
> **② Verify mastery** — **Feynman recitation** makes you explain each point out loud: in 60 seconds, translate the jargon into plain words, give a real-life analogy, and say what it is *not*. Scored out of 3 on the spot.
>
> **Understanding it isn't enough. You only know it when you can say it.** This isn't another tutor that explains things to you — it's a mentor that knows where every point sits in the book and checks whether you can explain it back.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Standard-green.svg)](https://agentskills.io)

> **Real-textbook trial (simulated):** a 442-page scanned *Advanced Mathematics* (Tongji, 7th ed.) compiled into 137 nodes / 263 structural edges. In a simulated exam-prep session, a cross-chapter answer spanning 3 chapters with 6 page locators was produced in **14.6 s**; crash-path triage, Feynman scoring and the no-invention fallback all behaved as specified. This is an agent simulation, not a human study — the detailed record stays out of this repo because it contains the book's table of contents.

Install in one command (Node.js 22.20+):

```bash
npx skills add chillchill416/textbook-to-mentor -g
```

**If "you only know it when you can say it" resonates, give it a ⭐** — so more students cramming for exams can find it.

</div>

> **Availability:** the GitHub repository is not created yet, so this command returns 404 until release day. The command is intentionally kept in the published README; create the repo before announcing. To locate an existing installation, run `npx skills list -g` — the actual directory varies by client (`~/.agents/skills/`, `~/.claude/skills/`, `~/.cursor/skills/`).

The shape of the map (illustrative — real dependency edges are built in Phase 2 from your own materials, with evidence):

```mermaid
flowchart TD
  scarcity["稀缺性 scarcity"] --> oc["机会成本 opportunity cost"]
  oc --> ca["比较优势 comparative advantage"]
  oc -.->|易混 confused with| sunk["沉没成本 sunk cost"]
```

Ask **"What is opportunity cost?"** and the mentor answers in four moves, not one:

> **Locate:** the first fork in the whole map — it grows out of scarcity (outline L3), and choice, next-best use, the sunk-cost contrast and comparative advantage all branch from here.
>
> **Upward**〔推断，可改〕: a common reading is that resources are scarce, so every choice gives something up; the cost is usually understood as more than the cash you paid — it includes the value of the best alternative you gave up (the synthetic outline lists "next-best use" under opportunity cost, outline L5 — a concept locator, not stated causality).
>
> **Downward**〔推断，可改〕: one common explanation is that it can be analogized to comparative advantage (whoever gives up less should specialize, outline L7); these causal links are not stated explicitly in the material.
>
> **Lateral**〔推断，可改〕: the mix-up is usually with sunk cost (outline L6) — money already spent and unrecoverable, not the best foregone alternative; a common decision rule is to look at opportunity cost, not sunk cost.
>
> **One line:** opportunity cost is what the best road you did not take would have given you.
>
> *Reference answer illustrating the protocol, written against the synthetic outline — not a quotation from a real textbook page. Lines marked 〔推断，可改〕 are inferences, not textbook causality.*

## What this is

Most book-to-skill tools explain the concept you ask about. This one puts the point back into the network it came from: where it comes from, what it leads to, what students confuse it with, and which locator says so.

More importantly, it splits the book into **must-learn / catch-up / skippable** — with the risk of each — so you can cover the backbone in days instead of reading page 1 to 500. Skipped topics are not thrown away: each keeps a minimal connector card and stays in scope for link questions. Crash mode is the floor; whole-map mastery is the bonus.

**What can actually be fed in today:** `scripts/build_skeleton.py` extracts chapters from **plain-text outlines (`.txt` / `.md`)**. PDF / PPTX / video files are only *probed* (type, size, title hierarchy hints); their outline is not exported. Export your material to a text outline first — `templates/outline.txt` shows the expected shape. A scanned PDF is flagged `needs_ocr: true` / `manual_outline_required: true`: OCR the table of contents, then tidy it into a text outline with `@pN` page markers (e.g. `1.1 映射与函数 @p1`); the script turns those into `locator.page`. OCR page numbers are B-grade and must be checked against the book. The three questions about material weighting still apply; see below.

## Who is this for

| Who | Situation | Pain |
|---|---|---|
| **Undergrads / grad students** (finals, postgrad exams, courses) | A few days to two weeks, a several-hundred-page textbook | "I read it, but I can't say anything with the book closed" — no idea what's essential vs. droppable |
| **Catching up on prerequisites / switching majors** | Need a new subject fast, no full semester | Don't know where to start; reading in page order is too slow |
| **People building reusable TA assets** | Same course taught repeatedly, want something conversational | Slides are static; the same question gets answered again and again |

**Not for**: people who want to learn at a semester's pace (this is a crash tool, not a course); people expecting auto-grading or a grade guarantee (we score by a rubric but promise no scores); people with only a scanned PDF who won't type up the table of contents (the scripts only extract plain-text outlines).

## Who else is doing this, and what is different

The education niche is real and has players: exam-prep skills cluster in the **hundreds to low thousands of stars** (GitHub API snapshot 2026-12-08; exact values drift). The closest neighbour is [textbook-anything](https://github.com/Alchemist-Jo/textbook-anything)*, which already does serious structural work — it traces where each prerequisite is used, builds connected exercises with full solutions, and checks transfer, with a 166-page sample textbook. Its deliverable, though, is a **newly generated textbook (HTML/PDF)**, not a mentor you can interrogate point by point.

\* Its README badge self-labels v0.4; the latest GitHub release/tag is v0.2.0.

We are not claiming an empty field. We are claiming a different deliverable:

| | textbook-anything (v0.4 badge*) | book-to-skill / Q&A banks | textbook-to-mentor |
|---|---|---|---|
| Output | A generated textbook (HTML/PDF; 166-page sample) | Callable methods, chapters, or answer keys | One conversational mentor skill: graph + crash path |
| Prerequisites | Traces where each prerequisite is used | Flat or none | Prerequisite → downstream edges, each with evidence |
| Source & evidence | Teaching notes | Not required | Locator (page / slide / outline line) + evidence per claim; no-evidence edges are marked `inferred` and kept out of the official graph |
| Exercises | Connected exercises with solutions; transfer check | Trigger tests / answer keys | Cross-chapter link questions + Feynman recitation |
| Interaction | Read the generated document | Retrieve a unit | Ask any point: four-step answer, on demand |
| Crash planning | None (model-budget tiers, not skip decisions) | None | Must-learn / catch-up / skippable, each risk-labelled |
| Install | `npx skills add Alchemist-Jo/textbook-anything --skill textbook-anything -g` | — | `npx skills add chillchill416/textbook-to-mentor -g` |

Three differences we hold to:

1. **Structure you can talk to.** Prerequisite tracing is not ours alone; turning it into an on-demand, four-step answer about *any* point is. textbook-anything hands you a document; we hand you a mentor.
2. **Crash-ready, not just thorough.** We decide must-learn / catch-up / skippable, keep minimal connector cards for skipped nodes, and fall back to prerequisites when an answer is wrong. A generated textbook does not make skip decisions.
3. **Two verifications of mastery.** Cross-chapter link questions and Feynman recitation test whole-map understanding; textbook-anything's transfer check is a different, exercise-level test with another purpose.

## Core mechanism: structure first

Phase 1 produces a **correction-ready chapter outline** from the table of contents — not a finished dependency graph. Real prerequisite → downstream edges are written in Phase 2, after each edge has evidence. An edge without evidence is marked `inferred` and kept out of the official graph.

Every node carries five things:

1. **One-line intuition** — what problem this concept solves, in plain language
2. **Prerequisites** — what you must understand first, and why
3. **Downstream** — which later concepts it enables, and where they appear
4. **Commonly confused with** — the idea students mix it up with, and exactly where the confusion happens
5. **Source** — a locator (page / slide / outline line / timestamp) plus evidence; anything the material did not say is marked as inference

## Answer protocol

Asked about a mature (`enriched`) concept, the mentor completes four steps in order:

```text
1. Locate    — where this point sits in the whole map
2. Connect   — upward (why it exists) / downward (what it enables) / lateral (what it is confused with)
3. Intuition — one sentence you can say out loud
4. Source    — a locator for each claim; label anything outside the material as additional context
```

A `skeleton_only` node uses a two-step fallback instead: **one-line intuition + known locator**, plus a minimal connector card if it was marked skippable. Never invent the three lines. Explaining the point and stopping counts as a failure for `enriched` nodes. This is an explicit contract kept by convention and worked-example self-check — **not an auto-grader**; the example above is the reference answer.

## Two lines: crash coach and mentor

- **Crash coach — when time is short.** Adds an **exam signal** drawn from user annotations or assessment cues in the authoritative source (always marked "inference, editable"), then gives a backbone path split into **must-learn / catch-up / skippable**, each with its risk. Wrong answers fall back to prerequisites. Skipped nodes are not dropped: each keeps a **minimal connector card** — one line, one incoming edge, one outgoing edge — and can still appear in cross-chapter link questions.
- **Mentor — when there is time.** Runs the four-step protocol above plus the two verification formats below.

**Crash is the floor; whole-map mastery is the bonus.**

## Verification: two formats, Feynman is the core

**★ Feynman recitation — turns "I read it" into "I can say it."** Terminology is allowed, but **stacking terms alone scores zero**: you must translate it into plain language, give a real-life analogy, and say what the concept is *not* (its boundary). Scored 3 items, one point each; 60 seconds is a cue, not scored.

> Why it works for exam prep: what's scarce before an exam isn't "one more read" — it's **finding the points where you only think you understand**. One Feynman prompt, 60 seconds, and the self-deception shows up. In the real simulation a student said "a derivative is speed" and got 2/3 — translation and analogy passed, but the boundary ("it isn't the function's value") was missing, so one point off, plus a corrected version.

- **Cross-chapter link questions**: span at least two chapters, require two or more nodes, and state causal connections explicitly

No skeleton-memorization tests, no novel-scenario transfer questions. Scoring is rubric-based by the agent plus a student self-rating for comparison — not auto-graded, and no score improvement is promised.

## Workflow

```text
Plain-text outline (.txt/.md, user-owned)   <-- the only format the scripts can extract today
        |
        v
Phase 0  Inventory   Ask 3 questions + probe -> weighting strategy
        |            * never guess weights from file counts
        v
Phase 1  Outline     Plain-text outline -> a CORRECTION-READY chapter outline
        |            * synthetic sample <1s (17 nodes); 442-page scanned real textbook trial: 137 nodes / 263 edges
        |            * show it for correction before adding detail; no dependency edges yet
        v
Phase 2  Edges       evidence-backed prerequisite/downstream edges + intuition /
        |            confusable / source / exam signal   (LLM compiler, in conversation)
        v
Phase 3  Evaluate    cross-chapter links + Feynman prompts  (LLM compiler, in conversation)
```

Phases 0–1 are scripted. **Phases 2–3 are completed by the LLM compiler in the chat**, following the checklist below.

### Material weighting: ask first, never guess

What a student has is whatever the instructor handed out. The compiler opens with three questions:

1. What materials did your instructor give you? (scan first, show the file list)
2. Which one do exams / assignments actually follow? (**the user's answer is authoritative — page counts cannot override it**)
3. Which are supplementary only? (downgrade)

| Material mix (target workflow) | Structure from | Exam weight from |
|---|---|---|
| Textbook + slides | Textbook TOC (exported to text) | Chapters covered in slides |
| Slides only | Heading hierarchy + slide order (exported to text) | Length / repetition |
| Textbook only | Textbook TOC (exported to text) | Exercise density / end-of-chapter questions |
| With video | Transcript by timestamp | Slides or user annotation |

PDF/PPTX/video are **detected but not parsed into an outline** by the current scripts; export their structure to `.txt`/`.md` first. Scanned PDFs additionally report `needs_ocr` — `probe_status: ok` then only means the file opened, not that an outline can be extracted. Slides are not a degraded copy of the textbook — **they are the instructor's own exam-scope annotation**. But weights must be confirmed by the user, never inferred by the script. Always ask for the exam scope; when the user has none, default to "the whole book is examinable" and say so.

## Compiler checklist (Phase 2–3, in-conversation by the LLM)

The scripts stop at Phase 1. The agent then writes these files directly into the bundle:

**Phase 2 — write:**

1. `nodes/<node-id>.md` — one card per skeleton node, following `templates/node.md`. Node ids are derived from the title (10-hex slug), **not sequential numbers**; copy the exact id from `.build/skeleton.json`.
2. `references/concept-graph.md` — Mermaid graph; solid lines only for evidence-backed dependencies, dashed lines for `inferred` structural edges.
3. `references/syllabus.md` — chapter ↔ node mapping that covers every skeleton node.
4. `BUILD_MANIFEST.json` — set `pipeline.current_phase` to `2` and record completed phases / timestamps. Start from `templates/manifest.json`; for a large book you may keep `current_phase: 1` and write cards in batches — the validator only checks cards that exist until you move to phase 2.
5. `SKILL.md` — copy the skill root's `SKILL.md` into the bundle root with `cp` (**never a symlink**, bundles get moved). The validator rejects a bundle without it.

For every card:

- Use `status: enriched` only when all five fields are backed by a real source; otherwise keep `skeleton_only`.
- Every prerequisite / downstream / confusable item needs a `concept_locator` **and** either `relation_evidence` (a quoted original causal sentence plus its locator) or `relation_inferred: true`. A page number alone is **not** relation evidence.
- `locator.source` must point to a real file; use a **locator value** (page / slide / outline line / timestamp), not just "page number".
- Verbatim quotation is capped at **25 characters in total per node** (all `relation_evidence` combined); `one_liner` must be original. This is an authoring rule — the validator does **not** check quote length or originality.

**Phase 3 — write:**

1. `evaluations/link-questions.md` — at least one cross-chapter question with two or more `target_nodes` and explicit causal connections.
2. `evaluations/feynman-prompts.md` — Feynman prompts with the "stacking terms alone is not an explanation" rule, analogy + boundary requirement, and scoring table.
3. `evaluations/mastery.json` — per-node snapshot: `node_id` / `status: master|weak|unknown` / `last_checked` / `error_count`.
4. `BUILD_MANIFEST.json` — set `pipeline.current_phase` to `3`.

Then run `python scripts/validate_bundle.py --bundle <bundle>`. It checks **structure only**: not answer quality, not source correctness, not quotation length.

## Quickstart (5 steps)

1. Put your materials in `<bundle>/materials/` — today that means a plain-text outline (`.txt` / `.md`); see `templates/outline.txt`. For a scanned PDF you do **not** need an OCR tool: open the table of contents and type the headings into a text file yourself. Add `@pN` to a heading to record its book page (e.g. `1.1 映射与函数 @p1`); `@P1` and `@p 1` also work.
2. Locate the installed skill directory — it contains `SKILL.md` and `scripts/`. Run `npx skills list -g` to find it; the path differs by client (`~/.agents/skills/`, `~/.claude/skills/`, `~/.cursor/skills/`). Then `cd` there.
3. Scan and confirm weighting. Copy `examples/sample-source/phase0-answers.json`, edit the three answers and the roles, then run. Paths under `roles` resolve relative to `--dir` — use bare file names such as `textbook-outline.txt`, not repo-relative paths.
   ```bash
   python scripts/scan_materials.py --dir ./<bundle>/materials --out ./<bundle>/.build/materials-report.json --confirm-with ./<bundle>/materials/answers.json
   ```
4. Build the correction-ready outline:
   ```bash
   python scripts/build_skeleton.py --outline ./<bundle>/materials/outline.txt --source ./<bundle>/materials/outline.txt --out ./<bundle>/.build/skeleton.json --skip-exercise-lines
   ```
5. With the skill installed in your agent, say **"Use textbook-to-mentor to turn my materials into a study mentor"**, then ask **"What is opportunity cost?"** The agent completes Phase 2–3 per the compiler checklist.

## Install & advanced usage

One command is enough (Node.js 22.20+):

```bash
npx skills add chillchill416/textbook-to-mentor -g
```

### Offline scripts: Phase 0–1 only

```bash
# 1. Scan materials and propose a weighting strategy
python scripts/scan_materials.py --dir ./my-materials --out ./my-bundle/.build/materials-report.json

# 2. Build the correction-ready outline (synthetic sample <1s / 17 nodes; 442-page scanned real textbook trial: 137 nodes / 263 edges)
python scripts/build_skeleton.py --outline ./my-materials/outline.txt --source ./my-materials/outline.txt --out ./my-bundle/.build/skeleton.json

# 3. Validate — a phase 1 bundle can PASS; FAIL usually means Phase 0 is unconfirmed or SKILL.md is missing
python scripts/validate_bundle.py --bundle ./my-bundle
```

Steps 1–2 only produce a `.build/` directory. The validator at step 3 will report `FAIL` until the LLM compiler has written the Phase 2–3 files from the checklist above; that failure is the expected signal that the compile is incomplete, not a script bug.

### End-to-end reproducible sample

```bash
bash scripts/rebuild_sample.sh
```

This rebuilds `examples/sample-bundle/` from `examples/sample-materials/` (including the title-derived node ids) and runs the validator end to end. The bundle is a **Phase 2 intermediate state** — some cards are still `skeleton_only` — but passes structure validation. Scan before/after reports are in `examples/sample-materials/scan-report-raw.json`.

## Output structure

```text
<book-slug>-mentor/
├── SKILL.md                    # Single entry: answer protocol + role routing
├── BUILD_MANIFEST.json         # Pipeline state + material weights + audit
├── references/
│   ├── concept-graph.md        # Phase 1 correctable outline graph (structural edges, NOT a dependency graph)
│   └── syllabus.md             # Chapter-to-node mapping
├── nodes/<node-id>.md          # Prereq / downstream / confused / intuition / locator
├── evaluations/
│   ├── link-questions.md       # Cross-chapter link questions
│   ├── feynman-prompts.md      # Feynman prompts + scoring
│   └── mastery.json            # Per-node mastery snapshot
└── .build/
    ├── materials-report.json   # Phase 0 output
    └── skeleton.json           # Phase 1 output (correction-ready outline)
```

## Why textbooks are better source material than business books

- The table of contents is already a prerequisite structure
- Summaries and exercises reveal which nodes the author considers essential
- End-of-chapter questions come with answers: a ready-made evaluation set
- Multiple books on the same subject make conflicts explicit

The trade-off: atomic skills, the invariant of business-book distillation, does not hold here. Our invariant is **structure first** — a node without its graph is meaningless.

## Boundaries

- Only user-owned textbooks and slides; this repository does not redistribute source material
- **Verbatim quotation: ≤25 characters in total per node** (all quoted evidence combined); `one_liner` must be original. Authoring rule, human/agent-enforced — the validator does not check it.
- Every node carries a locator (page / slide / outline line / timestamp); inferences are labeled separately
- No promises about grades, no replacement for teachers
- When the textbook itself is wrong, say so instead of repeating it

## Ecosystem

- [textbook-anything](https://github.com/Alchemist-Jo/textbook-anything) — prerequisite tracing and connected exercises into a generated textbook
- [cangjie-skill](https://github.com/kangarooking/cangjie-skill) — long content into atomic capability cards
- [nuwa-skill](https://github.com/alchaincyf/nuwa-skill) — distilling how people think
- [darwin-skill](https://github.com/alchaincyf/darwin-skill) — blind evaluation and ratchets

We are not building a general-purpose distiller or a general-purpose teaching engine. We do one thing: turn a specific set of course materials into a conversational, crash-ready knowledge network.

## Dependencies

- **Python 3.8+** — the three scripts use only the standard library
- **Optional** `pypdf` (PDF) / `python-pptx` (PPTX) — without them those files are probed but not parsed
- **Node.js 22.20+** — only for `npx skills add`
- An agent client that supports Agent Skills (Claude Code, Codex, Cursor, etc.)

## Roadmap

- [x] v0.1 — MVP skeleton: SKILL.md + four protocols + three scripts + validatable sample
- [x] v0.2 (partial) — Real textbook end to end: a 442-page scanned textbook produced 137 nodes / 263 structural edges; 4 representative enriched cards and cross-chapter evaluations pass 147/147 checks (see [VERIFICATION.md](./VERIFICATION.md)). Full 137-card Phase 2 and a **human** timed crash session are still pending; the simulated crash path passed.
- [ ] v0.3 — **Three synthetic subject demos** + one-command install (the current sample is a Phase 2 intermediate state, not a finished demo)
- [ ] v1.0 — Merge multiple textbooks in one subject, surface conflicts

## The outputs work without the skill

The compiled bundle is plain Markdown + JSON. `nodes/`, `references/concept-graph.md` and `references/syllabus.md` remain readable as a chapter outline and knowledge map even if you never install the skill or the project stops being updated. Install the skill for four-step answers, crash planning and evaluations; keep the files for offline review.

## Give it a ⭐

This project tests one idea: **exam-prep tools shouldn't optimize only for "how to explain it to you" — they should optimize for "how to check whether you actually know it."** If that resonates, a Star is the best vote; if you find a card that explains something wrong, an Issue is worth more than a Star.

Copy-ready launch copy for every channel: [LAUNCH_COPY.md](./LAUNCH_COPY.md).

## License

MIT, with a NOTICE exception for user materials — see [LICENSE](./LICENSE).
