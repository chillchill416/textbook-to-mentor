#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase 0 - scan teaching materials and propose a weighting strategy.

Read-only. Never modifies the source files. Optional deps (pypdf, python-pptx)
are used when available; otherwise the script falls back to file-name and
plain-text signals and records that fact in probe_status / deps_missing.

With --confirm-with, the three Phase-0 answers are written into the report
as user_answers and confirmed_by_user is set to true. This is the only
legitimate way to pass the Phase 0 gate.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

TYPE_MAP = {
    ".pdf": "pdf", ".pptx": "pptx", ".ppt": "pptx",
    ".doc": "doc", ".docx": "doc", ".md": "text",
    ".txt": "text", ".srt": "video", ".vtt": "video",
    ".mp4": "video", ".mp3": "video", ".mov": "video",
}
EXERCISE_RE = re.compile(r"习题|复习题|课后题|答案|exercise|answer|problem\s*set", re.I)
HEADING_RE = re.compile(
    r"^\s{0,8}(#{1,6}\s|幻灯片\s*\d+|\d+(?:\.\d+)*\.?\s|第[一二三四五六七八九十\d]+[章节篇])"
)
SLIDE_LINE_RE = re.compile(r"^\s{0,8}(幻灯片\s*\d+|课件|PPT\b)", re.I)
CHAPTER_LINE_RE = re.compile(r"^\s{0,8}(#{1,6}\s|\d+(?:\.\d+)*|第[一二三四五六七八九十\d]+[章节篇])")
TEXT_SUFFIXES = {".md", ".txt", ".srt", ".vtt"}
TEXT_ROLE_HINTS_SLIDES = ("slide", "ppt", "讲义", "课件", "幻灯片")


def detect_type(path: Path) -> str:
    return TYPE_MAP.get(path.suffix.lower(), "other")


def read_text(path: Path, limit: int = 400_000,
              suffixes: set[str] | None = None) -> tuple[str, str | None]:
    """Strictly decode a text-like file, returning (text, encoding_used).

    errors='ignore' is deliberately NOT used: it silently turns GBK/UTF-16
    into mojibake and prevents the fallback chain from ever running.

    Callers with a non-standard outline extension may pass ``suffixes`` to
    allow that one suffix while still sharing this single decoder.
    """
    allowed = TEXT_SUFFIXES if suffixes is None else suffixes
    if path.suffix.lower() not in allowed:
        return "", None
    try:
        raw = path.read_bytes()
    except OSError:
        return "", None
    encodings = ["utf-8-sig", "gbk", "utf-16"]
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        encodings = ["utf-16", "utf-8-sig", "gbk"]
    for enc in encodings:
        try:
            return raw.decode(enc)[:limit], enc
        except UnicodeDecodeError:
            continue
    return "", None


def pdf_signals(path: Path) -> dict:
    out = {"pages": None, "outline_depth": None, "exercise_signal": False,
           "text_layer_chars": None, "text_layer_sample_pages": None,
           "needs_ocr": False, "manual_outline_required": False,
           "probe_status": "fallback", "deps_missing": ["pypdf"]}
    try:
        from pypdf import PdfReader
    except ImportError:
        return out
    try:
        reader = PdfReader(str(path))
        out["deps_missing"] = []
        out["pages"] = len(reader.pages)

        def depth(items, level=1):
            d = 0
            for item in items:
                if isinstance(item, list):
                    d = max(d, depth(item, level + 1))
                else:
                    d = max(d, level)
            return d

        try:
            out["outline_depth"] = depth(reader.outline)
        except Exception:
            out["outline_depth"] = None
        sample = ""
        for page in reader.pages[:6]:
            sample += (page.extract_text() or "")[:8_000]
        # A scanned PDF still opens cleanly in pypdf and may carry bookmarks,
        # so probe_status=ok alone used to imply "Phase 1 can extract an
        # outline" when in fact no text layer exists. Record the gap explicitly.
        # Sample the middle of the book too: a text PDF whose first six pages
        # are cover/copyright/TOC must not be mistaken for a scan.
        probe_pages = list(reader.pages[:6])
        total = len(reader.pages)
        for idx in (total // 4, total // 2, 3 * total // 4):
            if 6 <= idx < total:
                probe_pages.append(reader.pages[idx])
        layer_chars = sum(len((p.extract_text() or "")[:2_000]) for p in probe_pages)
        out["text_layer_chars"] = layer_chars
        out["text_layer_sample_pages"] = len(probe_pages)
        out["needs_ocr"] = layer_chars < 200
        out["manual_outline_required"] = out["needs_ocr"]
        out["exercise_signal"] = bool(EXERCISE_RE.search(sample))
        out["probe_status"] = "ok"
    except Exception:
        out["probe_status"] = "failed"
    return out


def pptx_signals(path: Path) -> dict:
    out = {"slides": None, "outline_depth": None, "exercise_signal": False,
           "probe_status": "fallback", "deps_missing": ["python-pptx"]}
    try:
        from pptx import Presentation
    except ImportError:
        return out
    try:
        prs = Presentation(str(path))
        out["deps_missing"] = []
        out["slides"] = len(prs.slides)
        sample = []
        for slide in prs.slides:
            for shape in slide.shapes:
                if shape.has_text_frame:
                    text = shape.text_frame.text.strip()
                    if text:
                        sample.append(text[:200])
        joined = "\n".join(sample)
        numbered = [len(m.group(1).split("."))
                    for line in sample if (m := re.match(r"^(\d+(?:\.\d+)*)", line))]
        out["outline_depth"] = 1 + max(numbered) if numbered else 0
        out["exercise_signal"] = bool(EXERCISE_RE.search(joined))
        out["probe_status"] = "ok"
    except Exception:
        out["probe_status"] = "failed"
    return out


def classify_text_role(text: str, name: str, outline_depth: int) -> str:
    """book = textbook-like structure; slides = lecture-notes-like structure."""
    slide_hits = sum(1 for line in text.splitlines() if SLIDE_LINE_RE.match(line))
    chapter_hits = sum(1 for line in text.splitlines() if CHAPTER_LINE_RE.match(line))
    if slide_hits and slide_hits >= chapter_hits:
        return "slides"
    if chapter_hits >= 2:
        return "book"
    lowered = name.lower()
    if any(hint in lowered for hint in TEXT_ROLE_HINTS_SLIDES):
        return "slides"
    return "book" if outline_depth >= 2 else "slides"


def text_signals(text: str, name: str = "") -> dict:
    depths = []
    for line in text.splitlines():
        m = HEADING_RE.match(line)
        if not m:
            continue
        token = m.group(1).strip()
        if token.startswith("#"):
            depths.append(len(token))
        elif token[0].isdigit():
            depths.append(len(token.rstrip(". ").split(".")))
        else:
            depths.append(1)
    depth = max(depths) if depths else 0
    return {
        "outline_depth": depth,
        "exercise_signal": bool(EXERCISE_RE.search(text)),
        "text_role": classify_text_role(text, name, depth),
    }


def probe(path: Path) -> dict:
    ftype = detect_type(path)
    rec = {
        "path": str(path),
        "type": ftype,
        "size_kb": round(path.stat().st_size / 1024, 1),
        "pages": None, "slides": None, "outline_depth": None,
        "exercise_signal": False,
        "text_layer_chars": None,
        "needs_ocr": False,
        "manual_outline_required": False,
        "size_signal": "",
        "encoding": None,
        "text_role": None,
        "probe_status": "failed",
        "deps_missing": [],
    }
    if ftype == "pdf":
        rec.update(pdf_signals(path))
        rec["size_signal"] = f"{rec['pages']} pages" if rec["pages"] else "unknown pages"
    elif ftype == "pptx":
        rec.update(pptx_signals(path))
        rec["size_signal"] = f"{rec['slides']} slides" if rec["slides"] else "unknown slides"
    elif ftype == "doc":
        rec["probe_status"] = "fallback"
        rec["deps_missing"] = ["python-docx"]
        rec["size_signal"] = "unparsed document"
    elif ftype == "video":
        rec["probe_status"] = "fallback"
        rec["size_signal"] = "no transcript backend"
    else:
        text, encoding = read_text(path)
        rec["encoding"] = encoding
        if encoding:
            rec.update(text_signals(text, path.name))
            rec["probe_status"] = "ok"
            rec["size_signal"] = f"{len(text)} chars"
        else:
            rec["probe_status"] = "failed"
            rec["size_signal"] = "undecodable text"
    return rec


def propose_strategy(files: list[dict]) -> dict:
    effective = set()
    for f in files:
        if f["type"] == "text":
            effective.add("book" if f.get("text_role") == "book" else "slides")
        else:
            effective.add(f["type"])
    has_book = bool(effective & {"pdf", "doc", "book"})
    has_slides = bool(effective & {"pptx", "slides"})
    has_video = "video" in effective

    if has_book and has_slides:
        strategy, structural = "textbook_plus_slides", "textbook"
        weight = "PPT/讲义命中章节标高频；教材提供全集结构"
    elif has_book and has_video:
        strategy, structural = "textbook_plus_video", "textbook"
        weight = "视频按时间戳做解释层；教材提供结构"
    elif has_book:
        strategy, structural = "textbook_only", "textbook"
        weight = "教材目录定结构；例题密度/课后题/小结定考点权重"
    elif has_slides:
        strategy, structural = "slides_only", "slides"
        weight = "讲义标题层级+页序定结构；篇幅/重复出现定权重"
    elif has_video:
        strategy, structural = "video_only", "video"
        weight = "转写按时间戳分段；重复强调处定权重（最弱，建议补充材料）"
    else:
        strategy, structural = "unknown", "none"
        weight = "未识别到可用素材"

    # Never nominate a structural source from file names/extension alone when
    # the actual probe failed for a missing optional dependency (e.g. pypdf).
    blocked = [f for f in files
               if f.get("probe_status") == "failed" and f.get("deps_missing")]
    proposal = {
        "strategy": strategy,
        "suggested_structural_source": structural,
        "weight_note": weight,
        "is_inference": True,
        "must_confirm_with_user": True,
    }
    if blocked:
        missing = sorted({dep for f in blocked for dep in f["deps_missing"]})
        proposal["suggested_structural_source"] = "none"
        proposal["probe_blocked"] = True
        proposal["missing_deps"] = missing
        proposal["weight_note"] = (
            f"{weight}；但 {len(blocked)} 个文件探测失败（缺少依赖："
            f"{', '.join(missing)}），结构来源暂不指定，必须由用户确认后再定"
        )
    scanned = [f for f in files if f.get("needs_ocr")]
    if scanned:
        proposal["needs_ocr"] = True
        proposal["manual_outline_required"] = True
        proposal["weight_note"] += (
            f"；检测到 {len(scanned)} 份扫描版 PDF（前 6 页文本层字符数 <200）："
            "脚本不能从 PDF 直接抽大纲，也探测不到例题/课后题线索；"
            "需先 OCR 目录并整理为纯文本大纲，考频线索需另行确认"
        )
    return proposal


def relative_to(path: str, root: Path) -> str:
    try:
        return Path(path).resolve().relative_to(root).as_posix()
    except (ValueError, OSError):
        return Path(path).name


def apply_confirmation(report: dict, answers: dict, root: Path) -> None:
    required = ("what_materials", "what_counts_for_exam", "what_is_supplemental")
    missing = [key for key in required if not str(answers.get(key, "")).strip()]
    if missing:
        raise ValueError(f"--confirm-with missing answers: {missing}")
    report["roles"] = {
        role: [relative_to(p, root) for p in answers.get("roles", {}).get(role, [])]
        for role in ("AUTHORITATIVE", "STRUCTURAL", "SUPPLEMENTAL")
    }
    report["user_answers"] = {key: str(answers[key]).strip() for key in required}
    report["conflicts"] = answers.get("conflicts", [])
    if answers.get("_note"):
        report["_note"] = str(answers["_note"])
    report["confirmed_by_user"] = True
    report["proposal"]["is_inference"] = False
    report["proposal"]["must_confirm_with_user"] = False
    report["next_action"] = "Phase 0 已确认，可进入 Phase 1 骨架速出"


def main() -> int:
    ap = argparse.ArgumentParser(description="Phase 0: scan materials and propose weighting")
    ap.add_argument("--dir", required=True, help="directory containing teaching materials")
    ap.add_argument("--out", default="materials-report.json", help="output JSON path")
    ap.add_argument("--confirm-with", help="JSON file with the three user answers and roles")
    args = ap.parse_args()

    root = Path(args.dir).expanduser().resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2

    files = [probe(p) for p in sorted(root.rglob("*")) if p.is_file()
             and detect_type(p) != "other"]
    report = {
        "source_dir": str(root),
        "files": files,
        "roles": {
            "AUTHORITATIVE": [],
            "STRUCTURAL": [],
            "SUPPLEMENTAL": [],
        },
        "proposal": propose_strategy(files),
        "conflicts": [],
        "confirmed_by_user": False,
        "next_action": "展示文件清单并问用户三句：给了哪些/以哪份为准/哪些是补充",
    }
    if args.confirm_with:
        answers_path = Path(args.confirm_with).expanduser().resolve()
        try:
            answers = json.loads(answers_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as e:
            print(f"error: cannot read --confirm-with JSON: {e}", file=sys.stderr)
            return 2
        try:
            apply_confirmation(report, answers, root)
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2

    out = Path(args.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"scanned {len(files)} file(s) -> {out}")
    print(f"proposed strategy: {report['proposal']['strategy']} ({report['proposal']['weight_note']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
