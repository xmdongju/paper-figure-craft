#!/usr/bin/env python3
"""Static Anti-AI / CJK Orthography SVG Auditor + 3x Lossless PNG Renderer.

Zero external dependencies (Python 3.10+ stdlib only).
Handles Matplotlib 'pt' dimensions cleanly via exact CSS pixel conversion (pt * 96 / 72)
and waits synchronously for headless browser rendering so stale screenshots never occur.

Usage:
    python -B scripts/render_and_audit_svg.py path/to/figures/ --lang ja --out-dir /tmp/qa --scale 3
    python -B scripts/render_and_audit_svg.py fig1.svg --lang zh --json
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import importlib.util
import json
import math
import os
import re
import shutil
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from urllib.parse import quote

# ---------------------------------------------------------------------------
# Rule Tables
# ---------------------------------------------------------------------------

STUDENT_MEMO_TERMS: List[str] = [
    "教科書",
    "教材",
    "再描画",
    "課本",
    "课本",
    "作业",
    "作業",
    "本レポート",
    "本报告",
    "防误用",
    "防誤用",
    "TODO",
    "FIXME",
    "TBD",
]

AI_BANNER_PHRASES: List[str] = [
    "空間帰結",
    "結論：",
    "结论：",
    "まとめ：",
    "要点：",
    "核心结论",
    "Key Takeaway",
    "Takeaway:",
    "Conclusion:",
]

DECORATIVE_GLYPHS = re.compile(r"[▼▲◆★☆◀▶▸▪●■□🔹🔸📌💡✅❌]")
FOOTNOTE_GLYPH_RE = re.compile(r"※")
INTERNAL_FOOTER_RE = re.compile(
    r"^\s*(?:※\s*)?(?:注|註|资料来源|資料來源|数据来源|數據來源|来源|來源|出典|出所|口径|口徑|说明|說明|Note|Notes|Source|Sources|Data\s+source)\s*[：:]",
    re.IGNORECASE,
)
SLIDE_DECK_FONT_RE = re.compile(r"microsoft\s*yahei|微软雅黑", re.IGNORECASE)

EMBEDDED_CAPTION_RE = re.compile(
    r"^(?:図\s*\d+|图\s*\d+|Figure\s*\d+|Fig\.\s*\d+)\s*[　\s：:\.]", re.IGNORECASE
)

BULLET_LINE_RE = re.compile(r"^\s*[・•\-]\s+\S")

INLINE_CITE_RE = re.compile(r"\[\d+\]")

INFOGRAPHIC_GRAY_FILLS = {
    "#fafafa",
    "#f9f9f9",
    "#f8f9fa",
    "#f5f5f5",
    "#f4f4f4",
    "#f3f4f6",
    "#f2f2f2",
    "#f0f4f8",
    "#eff6ff",
    "#fef2f2",
    "#fffbeb",
    "#ecfdf5",
}

# Strictly Simplified-Chinese-only characters that NEVER belong in standard Japanese shinjitai.
JA_SC_LEAKS: Dict[str, str] = {
    "效": "効",
    "县": "県",
    "图": "図",
    "产": "産",
    "质": "質",
    "济": "済",
    "进": "進",
    "选": "選",
    "迁": "遷",
    "农": "農",
    "护": "護",
    "补": "補",
    "偿": "償",
    "统": "統",
    "东": "東",
    "华": "華",
    "发": "発",
    "经": "経",
    "规": "規",
    "划": "画",
    "网": "網",
    "络": "絡",
    "环": "環",
    "污": "汚",
    "转": "転",
    "协": "協",
    "调": "調",
    "结": "結",
    "构": "構",
    "据": "拠",
    "计": "計",
    "标": "標",
    "准": "準",
    "评": "評",
    "绩": "績",
    "设": "設",
    "备": "備",
    "资": "資",
    "业": "業",
    "时": "時",
    "间": "間",
    "车": "車",
    "铁": "鉄",
    "线": "線",
    "户": "戸",
    "邻": "隣",
    "边": "辺",
    "带": "帯",
    "级": "級",
    "层": "層",
    "类": "類",
    "别": "別",
    "实": "実",
    "际": "際",
    "态": "態",
    "势": "勢",
    "响": "響",
    "应": "応",
    "关": "関",
    "联": "連",
    "导": "導",
    "减": "減",
    "增": "増",
    "长": "長",
    "缩": "縮",
    "扩": "拡",
    "张": "張",
    "场": "場",
    "园": "園",
    "桥": "橋",
    "岛": "島",
    "岭": "嶺",
    "坝": "ダム/堰",
    "库": "庫",
    "厅": "庁",
    "门": "門",
    "开": "開",
    "闭": "閉",
    "从": "従",
    "为": "為",
    "对": "対",
    "电": "電",
    "气": "気",
    "飞": "飛",
    "轨": "軌",
    "运": "運",
    "输": "輸",
    "讯": "訊",
    "费": "費",
    "财": "財",
    "银": "銀",
    "贸": "貿",
    "购": "購",
    "销": "銷",
    "价": "価",
    "值": "値",
    "额": "額",
    "亿": "億",
    "岁": "歳",
    "历": "歴",
    "书": "書",
    "报": "報",
    "论": "論",
    "说": "説",
    "话": "話",
    "语": "語",
    "读": "読",
    "绘": "絵",
    "录": "録",
    "验": "験",
    "证": "証",
    "诊": "診",
    "专": "専",
    "硕": "碩",
    "师": "師",
    "员": "員",
    "职": "職",
    "劳": "労",
    "动": "動",
    "权": "権",
    "责": "責",
    "义": "義",
    "务": "務",
    "竞": "競",
    "优": "優",
    "胜": "勝",
    "负": "負",
    "损": "損",
    "险": "険",
    "难": "難",
    "稳": "穏",
    "变": "変",
    "换": "換",
    "复": "複/復",
    "杂": "雑",
    "简": "簡",
    "单": "単",
    "总": "総",
    "汇": "彙",
    "离": "離",
    "远": "遠",
    "宽": "寛",
    "轻": "軽",
    "热": "熱",
    "净": "浄",
    "绿": "緑",
    "蓝": "藍",
    "红": "紅",
    "黑": "黒",
}

JA_CALQUES: Dict[str, str] = {
    "成效": "成果 / 効果",
    "泥沙": "土砂",
    "戦略互動": "戦略的相互作用",
    "省会": "省都",
    "外転": "域外移転 / 周辺移転",
    "連営": "共同経営",
    "流転": "振替 / 融通",
    "減雇": "雇用減 / 雇用の喪失",
    "生着率": "活着率",
    "基層自治体": "基礎自治体",
    "口径差": "乖離 / 対象範囲のずれ",
    "校正R²": "調整済みR²",
    "策定難産": "策定難航",
}

ZH_KANA_RE = re.compile(r"[\u3041-\u3096\u30A1-\u30FA]")


@dataclass
class Issue:
    severity: str  # P0 | P1
    rule: str
    message: str


@dataclass
class FileAudit:
    file: str
    generator: str  # matplotlib | schematic
    width_css: int
    height_css: int
    raw_width: str
    raw_height: str
    text_node_count: int
    text_char_count: int
    issues: List[Issue]
    rendered_png: Optional[str] = None
    rendered_px: Optional[str] = None


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def local_tag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def parse_length_to_css_px(raw: Optional[str]) -> Optional[float]:
    if not raw:
        return None
    m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*([a-zA-Z%]*)\s*$", raw)
    if not m:
        return None
    val = float(m.group(1))
    unit = m.group(2).lower()
    if unit in ("", "px"):
        return val
    if unit == "pt":
        return val * 96.0 / 72.0
    if unit == "in":
        return val * 96.0
    if unit == "cm":
        return val * 96.0 / 2.54
    if unit == "mm":
        return val * 96.0 / 25.4
    return None


def parse_css_rgb(color: str) -> Optional[Tuple[int, int, int]]:
    c = color.strip().lower()
    if not c or c in ("none", "transparent"):
        return None
    if c == "white":
        return (255, 255, 255)
    if c == "black":
        return (0, 0, 0)
    if c.startswith("#"):
        hex_part = c[1:]
        if len(hex_part) == 3 and all(ch in "0123456789abcdef" for ch in hex_part):
            return (
                int(hex_part[0] * 2, 16),
                int(hex_part[1] * 2, 16),
                int(hex_part[2] * 2, 16),
            )
        if len(hex_part) == 6 and all(ch in "0123456789abcdef" for ch in hex_part):
            return (
                int(hex_part[0:2], 16),
                int(hex_part[2:4], 16),
                int(hex_part[4:6], 16),
            )
    m = re.match(r"^\s*rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)\s*$", c)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def parse_style_map(elem: ET.Element) -> Dict[str, str]:
    style_map: Dict[str, str] = {}
    style_str = elem.attrib.get("style", "")
    for part in style_str.split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            style_map[k.strip().lower()] = v.strip().lower()
    for attr in ("fill", "fill-opacity", "opacity", "stroke", "stroke-dasharray", "rx", "ry", "font-family"):
        if attr in elem.attrib:
            style_map[attr] = elem.attrib[attr].strip().lower()
    return style_map


def parse_svg_dimensions(root: ET.Element) -> Tuple[int, int, str, str]:
    raw_w = root.attrib.get("width", "")
    raw_h = root.attrib.get("height", "")
    w_px = parse_length_to_css_px(raw_w)
    h_px = parse_length_to_css_px(raw_h)

    if (w_px is None or h_px is None) and "viewBox" in root.attrib:
        parts = re.split(r"[\s,]+", root.attrib["viewBox"].strip())
        if len(parts) == 4:
            try:
                vb_w = float(parts[2])
                vb_h = float(parts[3])
                if w_px is None:
                    w_px = vb_w
                if h_px is None:
                    h_px = vb_h
            except ValueError:
                pass

    return (
        int(math.ceil(w_px)) if w_px else 0,
        int(math.ceil(h_px)) if h_px else 0,
        raw_w or "(viewBox)",
        raw_h or "(viewBox)",
    )


def detect_generator(svg_text: str, root: ET.Element) -> str:
    if "matplotlib" in svg_text.lower():
        return "matplotlib"
    for elem in root.iter():
        if elem.attrib.get("id") == "figure_1":
            return "matplotlib"
    return "schematic"


def read_png_dimensions(png_path: Path) -> Optional[Tuple[int, int]]:
    try:
        with png_path.open("rb") as fh:
            header = fh.read(24)
        if len(header) >= 24 and header[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", header[16:24])
            return (w, h)
    except Exception:
        return None
    return None


# ---------------------------------------------------------------------------
# Static Audit Engine
# ---------------------------------------------------------------------------


def audit_svg_file(path: Path, lang: str) -> FileAudit:
    issues: List[Issue] = []
    svg_text = path.read_text(encoding="utf-8", errors="replace")

    try:
        root = ET.fromstring(svg_text)
    except ET.ParseError as exc:
        return FileAudit(
            file=str(path),
            generator="unknown",
            width_css=0,
            height_css=0,
            raw_width="",
            raw_height="",
            text_node_count=0,
            text_char_count=0,
            issues=[Issue("P0", "xml-parse", f"Invalid SVG XML: {exc}")],
        )

    w_css, h_css, raw_w, raw_h = parse_svg_dimensions(root)
    generator = detect_generator(svg_text, root)

    if w_css <= 0 or h_css <= 0:
        issues.append(
            Issue(
                "P0",
                "missing-dimensions",
                "SVG lacks valid numeric width/height and viewBox.",
            )
        )

    # Extract visible text blocks from <text> elements and check schematic geometry/fonts
    parent_map = {child: parent for parent in root.iter() for child in parent}
    text_lines: List[str] = []
    rounded_boxes: List[float] = []
    heavily_rounded_boxes: List[float] = []
    pastel_fills: List[str] = []
    rect_boxes: List[Tuple[int, float, float, float, float, str, Optional[Tuple[int, int, int]]]] = []
    has_slide_deck_font = False
    for elem in root.iter():
        tag = local_tag(elem.tag)
        if tag == "text":
            joined = "".join(elem.itertext()).strip()
            if joined:
                text_lines.append(joined)
        if tag == "style" and elem.text and SLIDE_DECK_FONT_RE.search(elem.text):
            has_slide_deck_font = True
        if "font-family" in elem.attrib and SLIDE_DECK_FONT_RE.search(elem.attrib["font-family"]):
            has_slide_deck_font = True
        if "style" in elem.attrib and SLIDE_DECK_FONT_RE.search(elem.attrib["style"]):
            has_slide_deck_font = True

        # Check SVG visual anti-patterns on <rect> elements (schematics only)
        if generator == "schematic" and tag == "rect":
            st = parse_style_map(elem)
            fill = st.get("fill", "")
            rx_coord = parse_length_to_css_px(elem.attrib.get("x")) or 0.0
            ry_coord = parse_length_to_css_px(elem.attrib.get("y")) or 0.0
            rw = parse_length_to_css_px(elem.attrib.get("width")) or 0.0
            rh = parse_length_to_css_px(elem.attrib.get("height")) or 0.0
            rgb = parse_css_rgb(fill)

            # Track rounded-corner card density (excluding full-canvas backgrounds and tiny masks)
            is_canvas_bg = w_css > 0 and h_css > 0 and rw >= 0.9 * w_css and rh >= 0.9 * h_css
            is_label_mask = fill in ("#ffffff", "#fff", "white") and st.get("stroke", "none") in ("", "none") and rh <= 24
            if not is_canvas_bg:
                rect_boxes.append((id(parent_map.get(elem)), rx_coord, ry_coord, rw, rh, fill, rgb))
            if not is_canvas_bg and not is_label_mask and rw >= 45 and rh >= 22:
                rx_val = parse_length_to_css_px(st.get("rx"))
                ry_val = parse_length_to_css_px(st.get("ry"))
                if rx_val is None and ry_val is not None:
                    rx_val = ry_val
                elif ry_val is None and rx_val is not None:
                    ry_val = rx_val
                r_corner = max(rx_val or 0.0, ry_val or 0.0)
                if r_corner >= 3.0:
                    rounded_boxes.append(r_corner)
                if r_corner >= 6.0 and rw >= 55 and rh >= 24:
                    heavily_rounded_boxes.append(r_corner)

            # Flag wide gray/pastel summary cards as P0; medium shaded boxes (e.g. matrix cells) as P1 advisory
            already_flagged_fill = False
            if fill in INFOGRAPHIC_GRAY_FILLS and rh >= 45:
                if rw >= 320:
                    already_flagged_fill = True
                    issues.append(
                        Issue(
                            "P0",
                            "ai-summary-card",
                            f"Wide tinted/gray box ({int(rw)}x{int(rh)}, fill={fill}) resembles an AI infographic summary card.",
                        )
                    )
                elif rw >= 160:
                    already_flagged_fill = True
                    issues.append(
                        Issue(
                            "P1",
                            "shaded-box-check",
                            f"Medium shaded box ({int(rw)}x{int(rh)}, fill={fill}) — confirm it is a matrix/zone highlight, not a prose card.",
                        )
                    )

            # Flag pastel-tinted chromatic card fills in Track B diagrams (enforce pure #FFFFFF TikZ/line-art nodes)
            if not is_canvas_bg and not is_label_mask and not already_flagged_fill and rw >= 50 and rh >= 24 and rgb is not None:
                chroma = max(rgb) - min(rgb)
                if min(rgb) >= 185 and chroma >= 5:
                    pastel_fills.append(fill)

            # Flag translucent white label masks that let dashed lines bleed through
            if fill in ("#ffffff", "#fff", "white"):
                for op_key in ("fill-opacity", "opacity"):
                    if op_key in st:
                        try:
                            if 0.0 < float(st[op_key]) < 0.99:
                                issues.append(
                                    Issue(
                                        "P0",
                                        "translucent-mask",
                                        f"Translucent white <rect> ({op_key}={st[op_key]}) lets dashed borders bleed through text; use opaque 1.0.",
                                    )
                                )
                        except ValueError:
                            pass

    all_text = "\n".join(text_lines)
    non_ws_chars = len(re.sub(r"\s+", "", all_text))

    # 1. Student-memo / draft jargon
    for term in STUDENT_MEMO_TERMS:
        if term in all_text:
            issues.append(
                Issue(
                    "P0",
                    "student-memo",
                    f"Forbidden student-memo or draft term inside figure: '{term}'.",
                )
            )

    # 2. AI conclusion / takeaway banner labels
    for phrase in AI_BANNER_PHRASES:
        if phrase in all_text:
            issues.append(
                Issue(
                    "P0",
                    "ai-banner",
                    f"AI infographic takeaway banner phrase inside figure: '{phrase}'. Move commentary to prose.",
                )
            )

    # 3. Decorative glyphs, inline footnote markers, internal footers, bullets & duplicated figure titles
    bullet_hits = 0
    deco_hits: set[str] = set()
    has_inline_note_mark = False
    internal_footer_hits: List[str] = []
    for line in text_lines:
        if BULLET_LINE_RE.match(line):
            bullet_hits += 1
        for m in DECORATIVE_GLYPHS.finditer(line):
            deco_hits.add(m.group(0))
        if lang == "zh" and re.match(r"^\s*(?:※\s*)?出典\s*[：:]", line):
            pass  # Reported specifically by zh-source-style below
        elif INTERNAL_FOOTER_RE.match(line):
            internal_footer_hits.append(line[:40])
        elif FOOTNOTE_GLYPH_RE.search(line):
            has_inline_note_mark = True
        if EMBEDDED_CAPTION_RE.match(line):
            issues.append(
                Issue(
                    "P0",
                    "embedded-caption",
                    f"Figure title duplicated inside SVG ('{line[:32]}'). Captions belong in the manuscript.",
                )
            )

    if bullet_hits >= 2:
        issues.append(
            Issue(
                "P0",
                "bullet-list",
                f"Detected {bullet_hits} bulleted lines ('・'/'•') inside SVG. Strip prose lists to manuscript.",
            )
        )
    if deco_hits:
        joined_glyphs = " ".join(sorted(deco_hits))
        issues.append(
            Issue(
                "P0",
                "decorative-glyph",
                f"Decorative / badge glyph(s) inside SVG ({joined_glyphs}). Use plain data & clean typography.",
            )
        )
    if internal_footer_hits:
        issues.append(
            Issue(
                "P1",
                "internal-footer-note",
                f"Found internal note/source footer inside SVG canvas ('{internal_footer_hits[0]}'). Move notes/sources below the manuscript caption.",
            )
        )
    if has_inline_note_mark:
        issues.append(
            Issue(
                "P1",
                "inline-note-mark",
                "Found inline '※' note marker inside SVG; prefer moving explanatory notes below the manuscript caption.",
            )
        )

    if len(rounded_boxes) >= 3 or len(heavily_rounded_boxes) >= 2:
        max_rx = max(rounded_boxes + heavily_rounded_boxes)
        issues.append(
            Issue(
                "P1",
                "rounded-card-flowchart",
                f"Detected {len(rounded_boxes)} rounded-corner box(es) (rx/ry >= 3, max={max_rx:g}) — avoid symmetrical rounded-card AI flowcharts; use sharp architectural swimlanes/control gates (rx=0–1).",
            )
        )
    elif len(heavily_rounded_boxes) == 1:
        issues.append(
            Issue(
                "P1",
                "rounded-card-box",
                f"Detected heavily rounded box (rx/ry={heavily_rounded_boxes[0]:g} >= 6) — prefer sharp rectangular architectural nodes (rx=0–1) over slide-deck cards.",
            )
        )

    if lang == "zh" and has_slide_deck_font:
        issues.append(
            Issue(
                "P1",
                "slide-deck-font",
                "Detected 'Microsoft YaHei' in SVG font-family — for scholarly Chinese serif figures, prefer 'Times New Roman' + 'Noto Serif SC' / 'Source Han Serif SC' / 'SimSun'.",
            )
        )

    if pastel_fills:
        sample = ", ".join(sorted(set(pastel_fills))[:4])
        issues.append(
            Issue(
                "P1",
                "pastel-card-fill",
                f"Detected {len(pastel_fills)} pastel-tinted card fill(s) ({sample}) — Track B diagrams should use pure #FFFFFF TikZ/Kodansha line-art nodes instead of pastel-tinted cards.",
            )
        )

    if generator == "schematic" and rect_boxes:
        top_strip_fills: List[str] = []
        for idx_s, (spid, sx, sy, sw, sh, sfill, srgb) in enumerate(rect_boxes):
            if srgb is None or (max(srgb) - min(srgb)) < 15:
                continue
            if not (sw >= 50 and 1.5 <= sh <= 12.0 and sw / sh >= 5.0):
                continue
            has_host_card = any(
                idx_c != idx_s
                and cpid == spid
                and ch >= 24.0
                and abs(sx - cx) <= 3.0
                and abs(sy - cy) <= 3.0
                and abs(sw - cw) <= 6.0
                for idx_c, (cpid, cx, cy, cw, ch, _, _) in enumerate(rect_boxes)
            )
            is_standalone_bar = sw >= 80.0 and 2.0 <= sh <= 10.0 and (sw / sh) >= 8.0 and (max(srgb) - min(srgb)) >= 25
            if has_host_card or is_standalone_bar:
                top_strip_fills.append(sfill)
        if top_strip_fills:
            sample = ", ".join(sorted(set(top_strip_fills))[:4])
            issues.append(
                Issue(
                    "P1",
                    "colored-top-strip",
                    f"Detected {len(top_strip_fills)} thick colored accent strip(s) ({sample}) — remove slide-deck card header bars and use pure #FFFFFF TikZ/line-art rectangles.",
                )
            )

    # 4. Scattered inline citation tags
    cite_hits = INLINE_CITE_RE.findall(all_text)
    if len(cite_hits) >= 3:
        issues.append(
            Issue(
                "P0",
                "citation-clutter",
                f"Found {len(cite_hits)} inline '[n]' tags inside SVG ({', '.join(cite_hits[:5])}). Move sources to the caption note.",
            )
        )

    # 5. Language-specific orthography & calque hygiene
    if lang == "ja":
        found_sc = []
        for ch, fix in JA_SC_LEAKS.items():
            if ch in all_text:
                found_sc.append(f"{ch}→{fix}")
        if found_sc:
            issues.append(
                Issue(
                    "P0",
                    "ja-sc-leak",
                    f"Simplified Chinese / non-shinjitai character(s) in Japanese figure: {', '.join(found_sc[:10])}.",
                )
            )
        for bad, good in JA_CALQUES.items():
            if bad in all_text:
                issues.append(
                    Issue(
                        "P0",
                        "ja-calque",
                        f"Chinese calque / false friend in Japanese figure: '{bad}' → use '{good}'.",
                    )
                )
    elif lang == "zh":
        kana = ZH_KANA_RE.findall(all_text)
        if kana:
            issues.append(
                Issue(
                    "P0",
                    "zh-kana-leak",
                    f"Japanese kana leaked into Chinese figure: {''.join(sorted(set(kana))[:10])}.",
                )
            )
        if "出典：" in all_text:
            issues.append(
                Issue(
                    "P1",
                    "zh-source-style",
                    "Found Japanese '出典：' inside Chinese figure; move to '资料来源：' below caption.",
                )
            )

    # 6. High-whitespace check on schematic SVGs (P1 advisory)
    if generator == "schematic":
        if non_ws_chars > 320 or len(text_lines) > 48:
            issues.append(
                Issue(
                    "P1",
                    "text-density",
                    f"High text density in schematic ({len(text_lines)} nodes, {non_ws_chars} chars). Apply the 70% text-cut test.",
                )
            )

    return FileAudit(
        file=str(path),
        generator=generator,
        width_css=w_css,
        height_css=h_css,
        raw_width=raw_w,
        raw_height=raw_h,
        text_node_count=len(text_lines),
        text_char_count=non_ws_chars,
        issues=issues,
    )


# ---------------------------------------------------------------------------
# Synchronous 3x SVG -> PNG Renderer
# ---------------------------------------------------------------------------


def find_browser_executable() -> Optional[str]:
    candidates = [
        shutil.which("msedge"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for path in candidates:
        if path and Path(path).is_file():
            return path
    return None


def render_svg_to_png(
    svg_path: Path,
    out_png: Path,
    width_css: int,
    height_css: int,
    scale: float,
    preferred: str = "auto",
) -> Tuple[bool, str]:
    out_png.parent.mkdir(parents=True, exist_ok=True)
    w_css = max(width_css, 100)
    h_css = max(height_css, 80)

    # 1. Headless Edge / Chrome (best CJK font fidelity on Windows/macOS)
    if preferred in ("auto", "browser"):
        browser = find_browser_executable()
        if browser:
            abs_svg = svg_path.resolve()
            file_uri = "file:///" + quote(abs_svg.as_posix(), safe="/:")
            html = (
                "<!DOCTYPE html><html><head><meta charset='utf-8'>"
                "<style>html,body{margin:0;padding:0;background:#ffffff;overflow:hidden;}"
                f"img{{display:block;width:{w_css}px;height:{h_css}px;}}</style>"
                f"</head><body><img src='{file_uri}'/></body></html>"
            )
            with tempfile.TemporaryDirectory(prefix="pfc_render_") as tmpdir:
                html_path = Path(tmpdir) / "preview.html"
                html_path.write_text(html, encoding="utf-8")
                html_uri = "file:///" + quote(html_path.as_posix(), safe="/:")
                cmd = [
                    browser,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--hide-scrollbars",
                    "--allow-file-access-from-files",
                    f"--force-device-scale-factor={scale:g}",
                    f"--window-size={w_css},{h_css}",
                    f"--screenshot={out_png.resolve()}",
                    html_uri,
                ]
                res = subprocess.run(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                    timeout=60,
                )
                if out_png.is_file() and out_png.stat().st_size > 0:
                    return True, f"browser:{Path(browser).name}"
                # Fallback to legacy --headless if --headless=new unsupported
                cmd[1] = "--headless"
                res2 = subprocess.run(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                    timeout=60,
                )
                if out_png.is_file() and out_png.stat().st_size > 0:
                    return True, f"browser:{Path(browser).name}"
                err_msg = (res2.stderr or res.stderr).decode("utf-8", errors="replace").strip()
                if preferred == "browser":
                    return False, f"browser render failed: {err_msg[:200]}"

    # 2. CairoSVG (Python module)
    if preferred in ("auto", "cairosvg") and importlib.util.find_spec("cairosvg"):
        import cairosvg  # type: ignore[import-not-found]

        cairosvg.svg2png(
            url=str(svg_path.resolve()),
            write_to=str(out_png.resolve()),
            scale=scale,
            background_color="white",
        )
        if out_png.is_file() and out_png.stat().st_size > 0:
            return True, "cairosvg"

    # 3. Inkscape CLI
    inkscape = shutil.which("inkscape")
    if preferred in ("auto", "inkscape") and inkscape:
        dpi = int(round(96 * scale))
        subprocess.run(
            [
                inkscape,
                str(svg_path.resolve()),
                "--export-type=png",
                f"--export-filename={out_png.resolve()}",
                f"--export-dpi={dpi}",
                "--export-background=#ffffff",
                "--export-background-opacity=1.0",
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=60,
        )
        if out_png.is_file() and out_png.stat().st_size > 0:
            return True, "inkscape"

    # 4. rsvg-convert CLI
    rsvg = shutil.which("rsvg-convert")
    if preferred in ("auto", "rsvg") and rsvg:
        subprocess.run(
            [
                rsvg,
                "-z",
                f"{scale:g}",
                "-b",
                "white",
                "-o",
                str(out_png.resolve()),
                str(svg_path.resolve()),
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=60,
        )
        if out_png.is_file() and out_png.stat().st_size > 0:
            return True, "rsvg-convert"

    return False, "no working SVG->PNG renderer available (Edge/Chrome/cairosvg/inkscape/rsvg-convert)"


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------


def collect_svg_paths(inputs: List[str]) -> List[Path]:
    found: List[Path] = []
    for raw in inputs:
        p = Path(raw)
        if p.is_dir():
            found.extend(sorted(p.glob("*.svg")))
        elif p.is_file() and p.suffix.lower() == ".svg":
            found.append(p)
        else:
            print(f"WARNING: Skipping non-SVG or missing path: {raw}", file=sys.stderr)
    # Deduplicate while preserving order
    seen: set[Path] = set()
    unique: List[Path] = []
    for item in found:
        res = item.resolve()
        if res not in seen:
            seen.add(res)
            unique.append(item)
    return unique


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser(
        description="Audit SVG academic figures for AI infographic tells / CJK orthography and optionally render 3x PNG previews."
    )
    parser.add_argument(
        "targets",
        nargs="+",
        help="One or more SVG files or directories containing *.svg files.",
    )
    parser.add_argument(
        "--lang",
        choices=("ja", "zh", "en"),
        default="en",
        help="Target manuscript language for orthography & calque audit (default: en).",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Optional directory to write high-DPI rendered PNG previews for visual QA.",
    )
    parser.add_argument(
        "--scale",
        type=float,
        default=3.0,
        help="Render device scale factor when --out-dir is specified (default: 3.0).",
    )
    parser.add_argument(
        "--renderer",
        choices=("auto", "browser", "cairosvg", "inkscape", "rsvg"),
        default="auto",
        help="Preferred SVG->PNG rendering engine (default: auto).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output structured JSON report.",
    )
    parser.add_argument(
        "--no-fail",
        action="store_true",
        help="Always exit 0 even when P0 issues are found.",
    )
    args = parser.parse_args()

    svg_files = collect_svg_paths(args.targets)
    if not svg_files:
        print("ERROR: No SVG files found in provided targets.", file=sys.stderr)
        return 2

    audits: List[FileAudit] = []
    batch_issues: List[Issue] = []

    for svg_path in svg_files:
        result = audit_svg_file(svg_path, lang=args.lang)
        if args.out_dir is not None:
            out_png = args.out_dir / f"{svg_path.stem}.png"
            ok, backend = render_svg_to_png(
                svg_path=svg_path,
                out_png=out_png,
                width_css=result.width_css,
                height_css=result.height_css,
                scale=args.scale,
                preferred=args.renderer,
            )
            if ok:
                result.rendered_png = str(out_png)
                dims = read_png_dimensions(out_png)
                if dims:
                    result.rendered_px = f"{dims[0]}x{dims[1]} ({backend})"
                else:
                    result.rendered_px = f"rendered ({backend})"
            else:
                result.issues.append(
                    Issue("P0", "render-failed", f"PNG render failed: {backend}")
                )
        audits.append(result)

    # Batch check: poster-frame homogeneity across >= 3 schematic SVGs
    schematics = [a for a in audits if a.generator == "schematic" and a.width_css > 0]
    if len(schematics) >= 3:
        dims_set = {(a.width_css, a.height_css) for a in schematics}
        if len(dims_set) == 1:
            w, h = next(iter(dims_set))
            batch_issues.append(
                Issue(
                    "P1",
                    "poster-homogeneity",
                    f"All {len(schematics)} conceptual SVGs share identical {w}x{h} dimensions — vary canvas geometry naturally by content.",
                )
            )

    p0_total = sum(1 for a in audits for i in a.issues if i.severity == "P0") + sum(
        1 for i in batch_issues if i.severity == "P0"
    )
    p1_total = sum(1 for a in audits for i in a.issues if i.severity == "P1") + sum(
        1 for i in batch_issues if i.severity == "P1"
    )

    if args.json:
        payload = {
            "lang": args.lang,
            "files_checked": len(audits),
            "p0_count": p0_total,
            "p1_count": p1_total,
            "batch_issues": [asdict(i) for i in batch_issues],
            "files": [
                {
                    **asdict(a),
                    "issues": [asdict(i) for i in a.issues],
                }
                for a in audits
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(
            f"=== Paper Figure Craft: SVG Audit ({len(audits)} file(s), lang={args.lang}) ==="
        )
        for a in audits:
            p0 = sum(1 for i in a.issues if i.severity == "P0")
            p1 = sum(1 for i in a.issues if i.severity == "P1")
            badge = "PASS" if p0 == 0 and p1 == 0 else ("WARN" if p0 == 0 else "FAIL")
            png_note = f" | PNG: {a.rendered_px}" if a.rendered_px else ""
            print(
                f"[{badge}] {Path(a.file).name} | {a.generator} | {a.width_css}x{a.height_css}px (raw {a.raw_width} x {a.raw_height}) | text={a.text_node_count} nodes/{a.text_char_count} chars{png_note}"
            )
            for issue in a.issues:
                print(f"    - [{issue.severity}] ({issue.rule}) {issue.message}")
        for issue in batch_issues:
            print(f"[BATCH-{issue.severity}] ({issue.rule}) {issue.message}")
        print(f"Summary: P0={p0_total}, P1={p1_total}")

    if p0_total > 0 and not args.no_fail:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
