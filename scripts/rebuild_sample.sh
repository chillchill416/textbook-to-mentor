#!/usr/bin/env bash
# One command to rebuild examples/sample-bundle from examples/sample-materials.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

# Prefer python3 (Linux/macOS); fall back to python (some Windows installs).
if command -v python3 >/dev/null 2>&1; then
  PY=python3
elif command -v python >/dev/null 2>&1; then
  PY=python
else
  echo "error: python3 (or python) is required to rebuild the sample" >&2
  exit 2
fi

MAT="examples/sample-materials"
SRC="examples/sample-source"
BUNDLE="examples/sample-bundle"

mkdir -p "$BUNDLE/.build" "$BUNDLE/nodes" "$BUNDLE/references" "$BUNDLE/evaluations"

# Clear generated artifacts first: stale cards with old ids must never survive
# a rebuild (node ids are now title-derived, so old nXXX cards would linger).
rm -f "$BUNDLE"/nodes/*.md "$BUNDLE"/evaluations/* \
      "$BUNDLE"/references/*.md "$BUNDLE"/.build/*.json

# Phase 0: scan raw materials, then apply the recorded user answers.
"$PY" scripts/scan_materials.py \
  --dir "$MAT" \
  --out "$BUNDLE/.build/materials-report.json" \
  --confirm-with "$SRC/phase0-answers.json"

# The scanner records the absolute source dir. A distributed sample must not
# leak the builder's local path, so rewrite it to a repo-relative value.
"$PY" - "$BUNDLE/.build/materials-report.json" <<'PY'
import json
import sys
from pathlib import Path

p = Path(sys.argv[1])
d = json.loads(p.read_text(encoding="utf-8"))
d["source_dir"] = "examples/sample-materials"
for f in d.get("files", []):
    f["path"] = Path(f["path"]).name
d["roles"] = {
    role: [Path(x).name for x in paths]
    for role, paths in d.get("roles", {}).items()
}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
PY

# Phase 1: correctable chapter outline from the real structural source.
# Node ids are now derived from titles (see build_skeleton.slug), so copying
# the authored cards below keeps them attached to the right concepts.
"$PY" scripts/build_skeleton.py \
  --outline "$MAT/textbook-outline.txt" \
  --source "$MAT/textbook-outline.txt" \
  --skip-exercise-lines \
  --out "$BUNDLE/.build/skeleton.json"

# Phase 1.5: fold in the authored title correction and the supplemental nodes.
# They are NOT in the synthetic textbook outline (that outline is the "textbook"),
# so a plain rerun of build_skeleton.py would otherwise drop them. Keep the
# outline untouched and merge them into the correctable skeleton here instead.
"$PY" - "$BUNDLE" "$SRC" <<'PY'
import json
import sys
from pathlib import Path

bundle, src = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(Path("scripts").resolve()))
from build_skeleton import to_mermaid
from validate_bundle import parse_frontmatter

sp = bundle / ".build/skeleton.json"
sk = json.loads(sp.read_text(encoding="utf-8"))

# Title correction: the card is titled 沉没成本 (a concept name), not the
# outline's section label 沉没成本的区别. Ids are title-derived, so the id
# must move with it, and every structural edge must be redirected.
old_id, new_id = "n92c0426733", "n853c14522b"
for n in sk["nodes"]:
    if n["id"] == old_id:
        n["id"], n["title"] = new_id, "沉没成本"
for e in sk["edges"]:
    if e["from"] == old_id:
        e["from"] = new_id
    if e["to"] == old_id:
        e["to"] = new_id
sk["title_corrections"] = [{"from": old_id, "to": new_id,
                            "reason": "concept title corrected; id is title-derived"}]

# Supplemental cards carry status: supplemental. They live only in
# sample-source/nodes/ and get merged after Phase 1, never into the outline.
existing = {n["id"] for n in sk["nodes"]}
added = []
for card in sorted((src / "nodes").glob("*.md")):
    fields = parse_frontmatter(card.read_text(encoding="utf-8"))
    if fields.get("status") != "supplemental" or fields.get("id") in existing:
        continue
    sk["nodes"].append({
        "id": fields["id"], "title": fields["title"], "level": 2,
        "order": max(n["order"] for n in sk["nodes"]) + 1,
        "parent": None, "locator": fields.get("locator"),
        "status": "supplemental", "inferred": True, "supplemental": True,
    })
    existing.add(fields["id"])
    added.append(fields["id"])

sk["node_count"] = len(sk["nodes"])
sk["supplemental_node_count"] = len(added)
sk["mermaid"] = to_mermaid(sk["nodes"], sk["edges"])
sp.write_text(json.dumps(sk, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"merged {len(added)} supplemental node(s) + 1 title correction -> skeleton.json")
PY

# Phase 2/3 authored sample content (kept beside the raw materials).
# The bundle is an installable skill: copy the entry point as a real file
# (never a symlink, because bundles may be moved to another machine).
cp "$ROOT/SKILL.md" "$BUNDLE/SKILL.md"
cp "$SRC"/nodes/*.md "$BUNDLE/nodes/"
cp "$SRC"/evaluations/*.md "$BUNDLE/evaluations/"
cp "$SRC"/evaluations/mastery.json "$BUNDLE/evaluations/mastery.json"
cp "$SRC/BUILD_MANIFEST.json" "$BUNDLE/BUILD_MANIFEST.json"
cp "$SRC/syllabus.md" "$BUNDLE/references/syllabus.md"
cp "$SRC/supplemental-notes.md" "$BUNDLE/references/supplemental-notes.md"

# Concept graph is always rendered from the generated skeleton (new ids included).
"$PY" - "$BUNDLE" <<'PY'
import json
import sys
from pathlib import Path

bundle = Path(sys.argv[1])
skeleton = json.loads((bundle / ".build/skeleton.json").read_text(encoding="utf-8"))
text = (
    "# 概念大纲图（演示样例）\n\n"
    "> Phase 1 产出的是**可纠正的章节大纲**，不是依赖图。\n"
    "> 虚线均为结构边：contains（包含）/ order（同级顺序）；"
    "真正的依赖边须在 Phase 2 补上关系出处后生成。\n"
    "> 本图为合成样例，不来自任何真实教材。\n\n"
    "```mermaid\n" + skeleton["mermaid"] + "\n```\n"
)
(bundle / "references/concept-graph.md").write_text(text, encoding="utf-8")
PY

"$PY" scripts/validate_bundle.py --bundle "$BUNDLE"
