#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate a compiled mentor bundle against the v0.1 hard rules.

This is a REAL gate, not a string-presence check. It parses YAML frontmatter
(including nested mappings and lists of mappings), cross-checks node cards
against skeleton.json and BUILD_MANIFEST.json, verifies source locators,
enrichment evidence, evaluation questions and cross-chapter links, and
rejects unconfirmed cycles. Exits 0 only when all checks pass.

The YAML subset parser uses only the standard library (see parse_yaml).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
BASE_FIELDS = ["id", "title", "locator", "status", "inferred"]
ENRICHED_FIELDS = ["one_liner", "exam_signal", "exam_evidence",
                   "prerequisites", "downstream", "confusable"]
STATUSES = {"skeleton_only", "enriched", "supplemental"}
EXAM_SIGNALS = {"high", "medium", "low", "unknown"}
LOCATOR_KINDS = {"page", "slide", "timestamp", "outline"}
EVIDENCE_CLUE_RE = re.compile(r"习题|例题|复习|答案|小结|课后题|exercise|review|quiz|problem", re.I)
TARGET_RE = re.compile(r"`([A-Za-z0-9][A-Za-z0-9._-]*)`")
QUESTION_RE = re.compile(r"^#{2,4}\s+[LF]\d+[a-z]?\b", re.M)
CHAPTER_RE = re.compile(r"第\s*(\d+)\s*章|^(\d+)[\s.、]")


def check(cond: bool, ok: str, fail: str, results: list[str]) -> bool:
    results.append(("PASS " if cond else "FAIL ") + (ok if cond else fail))
    return bool(cond)


# ---------- minimal YAML subset parser (stdlib only) ----------
def _strip_comment(line: str) -> str:
    quote = None
    for i, ch in enumerate(line):
        if ch in ("'", '"'):
            quote = None if quote == ch else (quote or ch)
        if ch == "#" and quote is None and (i == 0 or line[i - 1].isspace()):
            return line[:i].rstrip()
    return line.rstrip()


def _scalar(value: str):
    value = value.strip()
    if value in ("", "null", "~"):
        return None
    if value.lower() in ("true", "false"):
        return value.lower() == "true"
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        return [_scalar(part) for part in inner.split(",")] if inner else []
    if value.startswith("{") and value.endswith("}"):
        out = {}
        for part in value[1:-1].split(","):
            if part.strip():
                key, val = _split_key(part)
                out[key] = _scalar(val or "")
        return out
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def _split_key(text: str) -> tuple[str, str | None]:
    m = re.match(r"^([^:]+):\s*(.*)$", text)
    if not m:
        return text.strip(), None
    return m.group(1).strip(), m.group(2).strip()


def _tree(lines: list[str]) -> list[dict]:
    root: list[dict] = []
    stack: list[tuple[int, list[dict]]] = [(-1, root)]
    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        content = _strip_comment(raw.strip())
        if not content:
            continue
        indent = len(raw) - len(raw.lstrip())
        while len(stack) > 1 and stack[-1][0] >= indent:
            stack.pop()
        node = {"content": content, "children": []}
        stack[-1][1].append(node)
        stack.append((indent, node["children"]))
    return root


def _item(node: dict):
    text = node["content"]
    if text.startswith("- "):
        text = text[2:].strip()
    if ":" in text and not text.startswith(("'", '"')):
        key, value = _split_key(text)
        out = {}
        if value not in (None, ""):
            out[key] = _scalar(value)
        else:
            out[key] = _convert(node["children"])
        for child in node["children"]:
            ck, cv = _split_key(child["content"])
            out[ck] = _scalar(cv) if cv not in (None, "") else _convert(child["children"])
        return out
    return _scalar(text)


def _convert(nodes: list[dict]):
    if not nodes:
        return None
    if all(n["content"].startswith("- ") for n in nodes):
        return [_item(n) for n in nodes]
    out = {}
    for n in nodes:
        key, value = _split_key(n["content"])
        out[key] = _scalar(value) if value not in (None, "") else _convert(n["children"])
    return out


def parse_yaml(text: str) -> dict:
    result = _convert(_tree(text.splitlines()))
    return result if isinstance(result, dict) else {}


def parse_frontmatter(text: str) -> dict:
    m = FRONTMATTER_RE.match(text)
    return parse_yaml(m.group(1)) if m else {}


# ---------- helpers ----------
def non_empty(value) -> bool:
    if value is None:
        return False
    if isinstance(value, (list, dict)):
        return bool(value)
    if isinstance(value, str):
        return bool(value.strip()) and value.strip() not in ("null", "~", "None")
    return value is not False


def source_exists(bundle: Path, source: str) -> bool:
    p = Path(source)
    if p.is_absolute():
        return p.is_file()
    return any(candidate.is_file() for candidate in (
        bundle / p, bundle.parent / p, bundle.parent.parent / p, Path.cwd() / p,
    ))


def node_chapter(node_id: str, by_id: dict) -> str | None:
    node = by_id.get(node_id)
    if not node:
        return None
    seen = set()
    while node and node.get("parent") and node["id"] not in seen:
        seen.add(node["id"])
        node = by_id.get(node["parent"])
    if not node:
        return None
    m = CHAPTER_RE.search(str(node.get("title", "")))
    return (m.group(1) or m.group(2)) if m else node["id"]


def questions_and_targets(text: str) -> list[tuple[str, list[str]]]:
    blocks, current, title = [], [], None
    for line in text.splitlines() + ["__EOF__"]:
        if QUESTION_RE.match(line):
            if title:
                blocks.append((title, current))
            title, current = line.strip(), []
        elif line == "__EOF__":
            if title:
                blocks.append((title, current))
        elif title and re.match(r"^\*\*target_nodes\*\*", line):
            current.extend(TARGET_RE.findall(line))
    return blocks


def mermaid_block(text: str) -> str:
    m = re.search(r"```mermaid\s*\n(.*?)```", text, re.S)
    return m.group(1) if m else ""


# ---------- main validation ----------
def validate(bundle: Path) -> tuple[bool, list[str]]:
    r: list[str] = []
    ok = True

    # The compiled bundle promises to be an installable mentor skill, so its
    # own SKILL.md entry point must be a real copied file with valid metadata.
    skill_path = bundle / "SKILL.md"
    ok &= check(skill_path.is_file(), "SKILL.md exists",
                "SKILL.md missing - bundle is not an installable skill", r)
    if skill_path.is_file():
        try:
            skill_fm = parse_frontmatter(skill_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            skill_fm = {}
        ok &= check(non_empty(skill_fm.get("name")) and non_empty(skill_fm.get("description")),
                    "SKILL.md has valid frontmatter name and description",
                    "SKILL.md frontmatter missing name or description", r)

    manifest_path = bundle / "BUILD_MANIFEST.json"
    ok &= check(manifest_path.is_file(), "BUILD_MANIFEST.json exists",
                "BUILD_MANIFEST.json missing", r)
    manifest = {}
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            ok &= check(isinstance(manifest, dict), "manifest is valid JSON object",
                        "manifest JSON is not an object", r)
        except json.JSONDecodeError as e:
            ok &= check(False, "", f"manifest JSON error: {e}", r)

    pipeline = manifest.get("pipeline", {}) if isinstance(manifest, dict) else {}
    current_phase = str(pipeline.get("current_phase", ""))
    completed = [str(p) for p in pipeline.get("completed", [])]
    ok &= check(current_phase in {"0", "1", "2", "3"},
                f"pipeline.current_phase valid ({current_phase})",
                f"pipeline.current_phase invalid: {current_phase!r}", r)

    report = {}
    report_path = bundle / ".build" / "materials-report.json"
    if report_path.is_file():
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            ok &= check(False, "", "materials-report.json invalid JSON", r)
    ok &= check(report_path.is_file(), ".build/materials-report.json exists",
                ".build/materials-report.json missing", r)
    ok &= check(report.get("confirmed_by_user") is True,
                "Phase 0 confirmed by user",
                "Phase 0 NOT confirmed - user weighting answers missing", r)
    answers = report.get("user_answers", {})
    answer_keys = ("what_materials", "what_counts_for_exam", "what_is_supplemental")
    ok &= check(isinstance(answers, dict) and all(non_empty(answers.get(k)) for k in answer_keys),
                "Phase 0 user_answers contains all three answers",
                "confirmed_by_user=true but user_answers missing one of the three questions", r)
    authoritative = report.get("roles", {}).get("AUTHORITATIVE", [])
    ok &= check(bool(authoritative), "AUTHORITATIVE source declared",
                "no AUTHORITATIVE source - exam signals have no valid source", r)
    files = report.get("files", [])
    ok &= check(all(f.get("probe_status") in {"ok", "fallback", "failed"} for f in files),
                "every file has a valid probe_status",
                "some files lack probe_status (ok/fallback/failed)", r)
    ok &= check(all(f.get("outline_depth") is not None or f.get("probe_status") != "ok"
                    for f in files),
                "unprobed files do not claim outline_depth=0",
                "a fallback/failed file claims outline_depth=0", r)
    ok &= check("0" in completed or current_phase == "0" or not completed,
                "completed phases include Phase 0",
                "pipeline claims progress but Phase 0 is not completed", r)

    skeleton_path = bundle / ".build" / "skeleton.json"
    ok &= check(skeleton_path.is_file(), ".build/skeleton.json exists",
                ".build/skeleton.json missing", r)
    skeleton = {}
    if skeleton_path.is_file():
        try:
            skeleton = json.loads(skeleton_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            ok &= check(False, "", "skeleton.json invalid JSON", r)
    sk_nodes = skeleton.get("nodes", [])
    sk_edges = skeleton.get("edges", [])
    by_id = {n["id"]: n for n in sk_nodes if isinstance(n, dict) and "id" in n}
    sk_ids = set(by_id)
    ok &= check(len(by_id) == len(sk_nodes) and len(sk_nodes) > 0,
                f"skeleton has {len(sk_nodes)} unique nodes",
                "skeleton nodes missing or contain duplicate ids", r)
    ok &= check(skeleton.get("role") == "correctable-outline",
                "Phase 1 declares correctable-outline role",
                "Phase 1 skeleton still claims to be a dependency graph", r)
    ok &= check(all(e.get("from") in sk_ids and e.get("to") in sk_ids for e in sk_edges),
                "all skeleton edges reference real nodes",
                "skeleton has dangling edges", r)
    ok &= check(all(e.get("kind") in {"contains", "order"} and
                    e.get("inferred") is True and e.get("is_dependency") is not True
                    for e in sk_edges),
                "Phase 1 edges are structural (contains/order), not dependencies",
                "Phase 1 edges claim to be dependencies or lack a structural kind", r)
    chapter_edges = [e for e in sk_edges if e.get("reason") == "chapter_order"]
    ok &= check(bool(chapter_edges), "chapter-level order edges exist",
                "no chapter_order edges - cross-chapter navigation impossible", r)

    cycles = skeleton.get("cycles", [])
    ok &= check(isinstance(cycles, list), "skeleton has cycles list",
                "skeleton lacks cycles list", r)
    ok &= check(bool(cycles) == bool(skeleton.get("needs_human_confirmation")),
                "needs_human_confirmation matches cycles",
                "needs_human_confirmation inconsistent with cycles", r)

    sk_source = str(skeleton.get("source") or "")
    ok &= check(bool(sk_source) and source_exists(bundle, sk_source),
                "skeleton.source points to a real file",
                f"skeleton.source {sk_source!r} is empty or points to a missing file", r)

    nodes = sorted((bundle / "nodes").glob("*.md")) if (bundle / "nodes").is_dir() else []
    ok &= check(bool(nodes), f"found {len(nodes)} node card(s)", "no node cards found", r)
    cards: dict[str, dict] = {}
    for node in nodes:
        text = node.read_text(encoding="utf-8")
        fields = parse_frontmatter(text)
        nid = fields.get("id")
        ok &= check(non_empty(nid), f"{node.name}: id present",
                    f"{node.name}: id missing", r)
        if not non_empty(nid):
            continue
        ok &= check(str(nid) == node.stem and nid not in cards,
                    f"{node.name}: id matches filename and is unique",
                    f"{node.name}: id {nid!r} does not match filename or is duplicated", r)
        ok &= check(nid in sk_ids, f"{node.name}: id exists in skeleton",
                    f"{node.name}: id {nid!r} not found in skeleton", r)
        # An id alone is not enough: after an outline correction a card can
        # silently attach to a different concept while keeping a valid id.
        sk_title = str(by_id.get(nid, {}).get("title", ""))
        card_title = fields.get("title")
        ok &= check(non_empty(card_title) and str(card_title) == sk_title,
                    f"{node.name}: title matches skeleton",
                    f"{node.name}: title {card_title!r} != skeleton title {sk_title!r}", r)
        cards[nid] = fields
        status = fields.get("status")
        ok &= check(status in STATUSES, f"{node.name}: status in enum",
                    f"{node.name}: invalid status {status!r}", r)
        inferred = fields.get("inferred")
        ok &= check(isinstance(inferred, bool), f"{node.name}: inferred is boolean",
                    f"{node.name}: inferred must be true/false, got {inferred!r}", r)
        locator = fields.get("locator")
        ok &= check(isinstance(locator, dict), f"{node.name}: locator is a mapping",
                    f"{node.name}: locator missing or not a mapping", r)
        if isinstance(locator, dict):
            source = str(locator.get("source") or "")
            ok &= check(bool(source) and source_exists(bundle, source),
                        f"{node.name}: locator.source points to a real file",
                        f"{node.name}: locator.source {source!r} empty or file missing", r)
            kind = locator.get("kind")
            ok &= check(kind in LOCATOR_KINDS, f"{node.name}: locator.kind valid",
                        f"{node.name}: invalid locator.kind {kind!r}", r)
            position = any(non_empty(locator.get(k))
                           for k in ("page", "slide", "timestamp", "line"))
            ok &= check(position, f"{node.name}: locator has a position",
                        f"{node.name}: locator has no page/slide/timestamp/line value", r)

        if status == "enriched":
            missing = [f for f in ENRICHED_FIELDS if not non_empty(fields.get(f))]
            ok &= check(not missing, f"{node.name}: enriched fields present",
                        f"{node.name}: missing enriched fields {missing}", r)
            ok &= check(non_empty(fields.get("one_liner")),
                        f"{node.name}: one_liner filled",
                        f"{node.name}: enriched but one_liner empty", r)
            # A textbook's very first knowledge node has no prerequisite by
            # definition. Never force an invented edge just to satisfy a
            # schema: allow an empty prerequisites list only when the card
            # explicitly says it is a starting point.
            empty_lists = [f for f in ("downstream", "confusable")
                           if not fields.get(f)]
            ok &= check(not empty_lists, f"{node.name}: downstream/confusable non-empty",
                        f"{node.name}: enriched but empty lists {empty_lists}", r)
            prereqs = fields.get("prerequisites") or []
            starting = str(fields.get("starting_point", "")).lower() == "true"
            ok &= check(bool(prereqs) or (starting and "起点" in text),
                        f"{node.name}: prerequisites present or declared starting point",
                        f"{node.name}: prerequisites empty needs "
                        "starting_point: true and 起点 explanation", r)
            signal = fields.get("exam_signal")
            ok &= check(signal in EXAM_SIGNALS, f"{node.name}: exam_signal in enum",
                        f"{node.name}: invalid exam_signal {signal!r}", r)
            evidence = str(fields.get("exam_evidence") or "")
            ok &= check(bool(evidence) and bool(EVIDENCE_CLUE_RE.search(evidence)),
                        f"{node.name}: exam_signal has assessment clue",
                        f"{node.name}: exam_evidence empty or lacks 习题/例题/复习 clue", r)
            ok &= check(not re.search(r"出现\s*\d+\s*次|出现次数", evidence),
                        f"{node.name}: exam evidence is not an occurrence count",
                        f"{node.name}: exam_evidence uses occurrence count instead of assessment clue", r)
            auth_names = [Path(str(a)).name for a in authoritative]
            mentioned = re.findall(r"[\w.-]+\.(?:pdf|pptx?|docx?|txt|md|srt|vtt)", evidence)
            bad = [m for m in mentioned if m not in auth_names]
            ok &= check(not bad, f"{node.name}: exam evidence cites AUTHORITATIVE only",
                        f"{node.name}: exam evidence cites non-authoritative source {bad}", r)
            for rel in ("prerequisites", "downstream", "confusable"):
                items = fields.get(rel) or []
                required_key = {"prerequisites": "why", "downstream": "how",
                                "confusable": "difference"}[rel]
                valid = all(isinstance(i, dict) and non_empty(i.get("id"))
                            and non_empty(i.get(required_key))
                            and non_empty(i.get("concept_locator"))
                            and isinstance(i.get("relation_inferred"), bool)
                            for i in items)
                ok &= check(valid, f"{node.name}: {rel} items well formed",
                            f"{node.name}: {rel} item missing "
                            f"id/{required_key}/concept_locator/relation_inferred", r)
                ok &= check(all(i.get("id") in sk_ids for i in items if isinstance(i, dict)),
                            f"{node.name}: {rel} targets exist",
                            f"{node.name}: {rel} references an unknown node id", r)
                ok &= check(all(i.get("relation_inferred") is True
                                or non_empty(i.get("relation_evidence")) for i in items
                                if isinstance(i, dict)),
                            f"{node.name}: {rel} solid edges have relation_evidence",
                            f"{node.name}: {rel} marks relation_inferred:false "
                            "without quoted relation_evidence", r)

        card = fields.get("connection_card")
        if card is not None:
            ok &= check(isinstance(card, dict) and non_empty(card.get("one_liner"))
                        and isinstance(card.get("inbound"), dict)
                        and isinstance(card.get("outbound"), dict)
                        and non_empty(card["inbound"].get("id"))
                        and non_empty(card["outbound"].get("id")),
                        f"{node.name}: connection_card well formed",
                        f"{node.name}: connection_card needs one_liner + inbound.id + outbound.id", r)
            if isinstance(card, dict):
                endpoints = {
                    k: card.get(k).get("id")
                    for k in ("inbound", "outbound")
                    if isinstance(card.get(k), dict)
                }
                ok &= check(
                    len(endpoints) == 2
                    and all(non_empty(value) and value in sk_ids
                            for value in endpoints.values()),
                    f"{node.name}: connection_card endpoints exist",
                    f"{node.name}: connection_card inbound/outbound ids must "
                    f"exist in skeleton, got {endpoints}", r)

    for cycle in cycles:
        confirmed = all(str(cards.get(cid, {}).get("cycle_confirmed", "")).lower() == "true"
                        for cid in cycle)
        ok &= check(confirmed, f"cycle {cycle} confirmed via cycle_confirmed: true",
                    f"cycle {cycle} lacks cycle_confirmed: true on every node", r)

    if skeleton_path.is_file():
        bad_edges = [e for e in sk_edges
                     if not e.get("evidence") and e.get("inferred") is not True]
        ok &= check(not bad_edges,
                    "all edges have evidence or inferred flag",
                    f"{len(bad_edges)} edge(s) lack provenance", r)

    link = bundle / "evaluations" / "link-questions.md"
    feynman = bundle / "evaluations" / "feynman-prompts.md"
    link_text = link.read_text(encoding="utf-8") if link.is_file() else ""
    fey_text = feynman.read_text(encoding="utf-8") if feynman.is_file() else ""
    link_q = questions_and_targets(link_text)
    fey_q = questions_and_targets(fey_text)
    ok &= check(len(link_q) >= 1, "at least one cross-chapter link question",
                "evaluations/link-questions.md has no parseable question", r)
    ok &= check(len(fey_q) >= 1, "at least one Feynman prompt",
                "evaluations/feynman-prompts.md has no parseable question", r)
    ok &= check("只堆术语" in fey_text and "生活类比" in fey_text and "边界" in fey_text,
                "Feynman prompts require translation, analogy and boundary",
                "evaluations/feynman-prompts.md lacks the only-fail rule or analogy/boundary rule", r)
    for title, targets in link_q:
        ok &= check(len(targets) >= 2, f"{title}: >=2 target_nodes",
                    f"{title}: only {len(targets)} target_nodes", r)
        ok &= check(all(t in sk_ids for t in targets), f"{title}: targets exist",
                    f"{title}: unknown target_nodes {[t for t in targets if t not in sk_ids]}", r)
        chapters = {node_chapter(t, by_id) for t in targets}
        chapters.discard(None)
        ok &= check(len(chapters) >= 2, f"{title}: spans >=2 chapters",
                    f"{title}: targets all in one chapter {chapters}", r)
    for title, targets in fey_q:
        ok &= check(len(targets) >= 2, f"{title}: >=2 target_nodes",
                    f"{title}: only {len(targets)} target_nodes", r)
        ok &= check(all(t in sk_ids for t in targets), f"{title}: targets exist",
                    f"{title}: unknown target_nodes {[t for t in targets if t not in sk_ids]}", r)

    graph = bundle / "references" / "concept-graph.md"
    graph_text = graph.read_text(encoding="utf-8") if graph.is_file() else ""
    block = mermaid_block(graph_text)
    ok &= check(bool(block), "Mermaid concept graph present",
                "references/concept-graph.md missing or has no mermaid block", r)
    ok &= check(len(block) >= 2 and sum(1 for nid in sk_ids if re.search(rf"\b{re.escape(nid)}\[", block)) >= 2,
                "Mermaid contains real skeleton nodes",
                "Mermaid block does not contain at least two real skeleton nodes", r)

    syllabus = bundle / "references" / "syllabus.md"
    syllabus_text = syllabus.read_text(encoding="utf-8") if syllabus.is_file() else ""
    ok &= check(syllabus.is_file() and all(nid in syllabus_text for nid in sk_ids),
                "syllabus.md maps all skeleton nodes",
                "references/syllabus.md missing or does not map all skeleton nodes", r)

    if current_phase in {"2", "3"}:
        ok &= check(set(cards) == sk_ids,
                    f"phase {current_phase}: every skeleton node has a card",
                    f"phase {current_phase}: missing cards for {sorted(sk_ids - set(cards))}", r)
    statuses = [c.get("status") for c in cards.values()]
    if current_phase == "2":
        ok &= check("skeleton_only" in statuses,
                    "phase 2: skeleton_only cards still exist",
                    "phase 2 marked but no skeleton_only card - details falsely complete", r)
    if current_phase == "3":
        ok &= check("skeleton_only" not in statuses and bool(link.is_file()) and bool(feynman.is_file()),
                    "phase 3: all nodes enriched and evaluations present",
                    "phase 3 marked but nodes still skeleton_only or evaluations missing", r)
    if "2" in completed:
        ok &= check(skeleton_path.is_file() and bool(cards),
                    "completed phase 2 has skeleton and node cards",
                    "completed phase 2 but skeleton or node cards missing", r)
    if "3" in completed:
        ok &= check(link.is_file() and feynman.is_file(),
                    "completed phase 3 has evaluations",
                    "completed phase 3 but evaluations missing", r)

    return bool(ok), r


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate a textbook-to-mentor bundle")
    ap.add_argument("--bundle", required=True, help="bundle directory")
    args = ap.parse_args()
    bundle = Path(args.bundle).expanduser().resolve()
    if not bundle.is_dir():
        print(f"error: not a directory: {bundle}", file=sys.stderr)
        return 2
    ok, results = validate(bundle)
    print("\n".join(results))
    print(f"\n{'PASS' if ok else 'FAIL'}: {bundle}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
