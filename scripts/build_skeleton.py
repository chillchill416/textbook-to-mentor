#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 1 - build a CORRECTABLE CHAPTER OUTLINE from an outline in seconds.

Input: an outline text file. Each line is a heading; indentation (auto-detected
unit, 2 spaces or one tab) or Markdown '#' marks nesting.

Append ``@pN`` to a heading to record the book page where it starts, e.g.
``1.1 第一节 映射与函数 @p1``. The marker is stripped from the title and
stored as ``locator.page`` with ``locator.kind: page``. ``@P1`` and ``@p 1``
are accepted as well. Without a marker the node keeps ``locator.kind: outline``
and a null page, which is only acceptable for Phase 1 correction, not for an
enriched card. Duplicate headings are rejected: a title-derived id must stay
unambiguous, and a numeric suffix would silently move cards after an insertion.

Per the v0.1 decision this is NOT a dependency graph: edges are structural
(`contains` / `order`) and are all inferred. True prerequisite edges are only
created in Phase 2 once evidence exists.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

# Reuse the strict decoder instead of duplicating the encoding fallback chain.
# build_skeleton.py and scan_materials.py live side by side in scripts/.
try:
    from scan_materials import read_text
except ImportError as exc:  # pragma: no cover - only when scripts are separated
    raise SystemExit("build_skeleton.py must live beside scan_materials.py") from exc

EXERCISE_ONLY_RE = re.compile(
    r"^\s*(习题|复习题|课后题|答案|exercise|answer|problem\s*set)\s*$", re.I
)


def parse_line(line: str, indent_unit: int = 2) -> tuple[int, str] | None:
    stripped = line.strip()
    if not stripped:
        return None
    # HTML comments are provenance/declaration notes, never knowledge nodes.
    if stripped.startswith("<!--") and stripped.endswith("-->"):
        return None
    if stripped.startswith("#"):
        level = len(stripped) - len(stripped.lstrip("#"))
        return level, stripped.lstrip("# ").strip()
    m = re.match(r"^(\d+(?:\.\d+)*)\s*[.、]?\s*(.+)$", stripped)
    if m:
        return len(m.group(1).split(".")), m.group(2).strip()
    if re.match(r"^第[一二三四五六七八九十\d]+[章节篇]", stripped):
        return 1, stripped
    indent = line[: len(line) - len(line.lstrip(" \t"))]
    if "\t" in indent:
        level = 1 + indent.count("\t")
    else:
        level = 1 + len(indent) // max(1, indent_unit)
    return level, stripped


def detect_indent_unit(lines: list[str]) -> int:
    """Smallest positive space-indent among plain (non-numbered) headings."""
    units = []
    for line in lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^\s*(\d+(?:\.\d+)*|第[一二三四五六七八九十\d]+[章节篇])", line.lstrip()):
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent > 0:
            units.append(indent)
    return min(units) if units else 2


def slug(title: str, index: int, used: set[str]) -> str:
    """Stable id derived from the title, never from the node's position.

    Inserting or reordering outline lines must not renumber existing nodes;
    order changes go into the `order` field instead. Identical titles are
    rejected outright: a suffix would move existing cards when a line is
    inserted, which is worse than asking the author to rename the heading.
    """
    digest = hashlib.sha1(title.encode("utf-8")).hexdigest()[:10]
    base = f"n{digest}"  # leading 'n' keeps Mermaid ids letter-starting
    if base in used:
        raise ValueError(
            f"duplicate heading {title!r}: title-derived ids must stay unique"
        )
    used.add(base)
    return base


def tarjan_cycles(nodes: list[dict], edges: list[dict]) -> list[list[str]]:
    """Return strongly connected components that are real cycles."""
    ids = [n["id"] for n in nodes]
    adj: dict[str, list[str]] = defaultdict(list)
    for e in edges:
        adj[e["from"]].append(e["to"])
    index_counter = [0]
    indices, low, on_stack, stack, cycles = {}, {}, set(), [], []

    def strongconnect(v: str):
        indices[v] = low[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack.add(v)
        for w in adj[v]:
            if w not in indices:
                strongconnect(w)
                low[v] = min(low[v], low[w])
            elif w in on_stack:
                low[v] = min(low[v], indices[w])
        if low[v] == indices[v]:
            component = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                component.append(w)
                if w == v:
                    break
            self_loop = len(component) == 1 and component[0] in adj[component[0]]
            if len(component) > 1 or self_loop:
                cycles.append(sorted(component))

    for node_id in ids:
        if node_id not in indices:
            strongconnect(node_id)
    return sorted(cycles)


def build(outline: str, source: str, skip_exercise_lines: bool = False) -> dict:
    lines = outline.splitlines()
    unit = detect_indent_unit(lines)
    raw = []
    for line in lines:
        if skip_exercise_lines and EXERCISE_ONLY_RE.match(line):
            continue
        parsed = parse_line(line, unit)
        if parsed:
            raw.append(parsed)
    if not raw:
        raise ValueError("outline contains no headings")

    nodes, stack, used_ids = [], [], set()
    for level, title in raw:
        page_match = re.search(r"\s*@[pP]\s*(\d+)\s*$", title)
        page = int(page_match.group(1)) if page_match else None
        if page_match:
            title = title[: page_match.start()].strip()
        if not title:
            continue
        while stack and stack[-1][0] >= level:
            stack.pop()
        parent = stack[-1][1]["id"] if stack else None
        idx = len(nodes) + 1
        node = {
            "id": slug(title, idx, used_ids),
            "title": title,
            "level": level,
            "order": idx,
            "parent": parent,
            "locator": {
                "source": source,
                "page": page,
                "kind": "page" if page is not None else "outline",
            },
            "status": "skeleton_only",
            "inferred": True,
        }
        nodes.append(node)
        stack.append((level, node))

    edges = []
    seen: set[tuple[str, str]] = set()

    def add_edge(src: str, dst: str, reason: str, kind: str):
        if src == dst or (src, dst) in seen:
            return
        seen.add((src, dst))
        edges.append({
            "from": src, "to": dst, "reason": reason, "kind": kind,
            "inferred": True, "is_dependency": False, "evidence": None,
        })

    for node in nodes:
        if node["parent"]:
            add_edge(node["parent"], node["id"], "nesting", "contains")

    by_level: dict[int, list[dict]] = defaultdict(list)
    for node in nodes:
        by_level[node["level"]].append(node)
    for group in by_level.values():
        for first, second in zip(group, group[1:]):
            add_edge(first["id"], second["id"], "chapter_order", "order")

    cycles = tarjan_cycles(nodes, edges)
    return {
        "source": source,
        "phase": "1-skeleton",
        "role": "correctable-outline",
        "node_count": len(nodes),
        "nodes": nodes,
        "edges": edges,
        "mermaid": to_mermaid(nodes, edges),
        "cycles": cycles,
        "needs_human_confirmation": bool(cycles),
        "warning": ("Phase 1 outline only. Edges are structural (contains/order), "
                    "not dependencies. Show this to the user before Phase 2."),
    }


def to_mermaid(nodes: list[dict], edges: list[dict]) -> str:
    lines = ["flowchart TD"]
    for n in nodes:
        safe = n["title"].replace('"', "'")
        lines.append(f'  {n["id"]}["{safe}"]')
    for e in edges:
        lines.append(f'  {e["from"]} -.->|{e["reason"]}| {e["to"]}')
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Phase 1: outline -> skeleton.json")
    ap.add_argument("--outline", required=True, help="plain-text outline file")
    ap.add_argument("--source", default="unknown", help="source material name (a real file path)")
    ap.add_argument("--out", default="skeleton.json")
    ap.add_argument("--skip-exercise-lines", action="store_true",
                    help="ignore bare 习题/答案 lines (section markers, not knowledge nodes)")
    args = ap.parse_args()

    outline_path = Path(args.outline).expanduser().resolve()
    if not outline_path.is_file():
        print(f"error: outline not found: {outline_path}", file=sys.stderr)
        return 2
    # Any plain-text outline filename is allowed; the decoder itself tries
    # utf-8-sig -> gbk -> utf-16 (or utf-16 first on a BOM) and never uses
    # errors='ignore', so a GBK outline can no longer turn into silent mojibake.
    text, encoding = read_text(outline_path, suffixes={outline_path.suffix.lower()})
    if encoding is None:
        print(f"error: cannot decode outline as utf-8/gbk/utf-16: {outline_path}",
              file=sys.stderr)
        return 2
    skeleton = build(text, args.source, args.skip_exercise_lines)
    out = Path(args.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(skeleton, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"built {skeleton['node_count']} nodes / {len(skeleton['edges'])} "
          f"structural edges -> {out}")
    if skeleton["cycles"]:
        print(f"WARNING: {len(skeleton['cycles'])} cycle(s) need human confirmation: "
              f"{skeleton['cycles']}")
    print("Mermaid preview:")
    print(skeleton["mermaid"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
