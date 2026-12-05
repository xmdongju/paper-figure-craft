#!/usr/bin/env python3
"""Inspect local Python, Matplotlib, CJK/Latin fonts, and SVG->PNG renderers.

Zero external dependencies beyond stdlib (Matplotlib is checked dynamically).
Usage:
    python -B scripts/check_matplotlib_env.py
    python -B scripts/check_matplotlib_env.py --json
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import importlib.util
import json
import os
import platform
import shutil
from pathlib import Path
from typing import Dict, List, Optional

FONT_CANDIDATES: Dict[str, List[str]] = {
    "ja_sans": [
        "Yu Gothic",
        "Meiryo",
        "Hiragino Sans",
        "Noto Sans CJK JP",
        "Source Han Sans JP",
        "IPAexGothic",
        "MS Gothic",
    ],
    "ja_serif": [
        "Yu Mincho",
        "Hiragino Mincho ProN",
        "Noto Serif CJK JP",
        "Source Han Serif JP",
        "IPAexMincho",
        "MS Mincho",
    ],
    "zh_sans": [
        "Microsoft YaHei",
        "SimHei",
        "PingFang SC",
        "Noto Sans CJK SC",
        "Source Han Sans SC",
        "WenQuanYi Zen Hei",
    ],
    "zh_serif": [
        "SimSun",
        "NSimSun",
        "Songti SC",
        "Noto Serif CJK SC",
        "Source Han Serif SC",
    ],
    "latin": [
        "Arial",
        "Helvetica",
        "Times New Roman",
        "Liberation Sans",
        "DejaVu Sans",
    ],
}


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def detect_renderers() -> Dict[str, Optional[str]]:
    renderers: Dict[str, Optional[str]] = {}

    edge_candidates = [
        shutil.which("msedge"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    renderers["msedge"] = next(
        (p for p in edge_candidates if p and Path(p).is_file()), None
    )

    chrome_candidates = [
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    renderers["chrome"] = next(
        (p for p in chrome_candidates if p and Path(p).is_file()), None
    )

    renderers["inkscape"] = shutil.which("inkscape")
    renderers["rsvg-convert"] = shutil.which("rsvg-convert")
    renderers["cairosvg"] = (
        "python-module" if importlib.util.find_spec("cairosvg") else None
    )
    return renderers


def inspect_matplotlib() -> Dict[str, object]:
    info: Dict[str, object] = {
        "installed": False,
        "version": None,
        "installed_fonts": {k: [] for k in FONT_CANDIDATES},
        "recommended_sans_serif": {},
    }
    try:
        import matplotlib
        from matplotlib import font_manager

        info["installed"] = True
        info["version"] = matplotlib.__version__
        available = {f.name for f in font_manager.fontManager.ttflist}

        matched: Dict[str, List[str]] = {}
        for group, candidates in FONT_CANDIDATES.items():
            matched[group] = [name for name in candidates if name in available]
        info["installed_fonts"] = matched

        info["recommended_sans_serif"] = {
            "ja": matched["ja_sans"] + matched["latin"],
            "zh": matched["zh_sans"] + matched["latin"],
            "en": matched["latin"],
        }
    except Exception as exc:
        info["error"] = str(exc)
    return info


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser(
        description="Check local Matplotlib, CJK/Latin font installation, and SVG->PNG renderers."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON instead of human-readable summary.",
    )
    args = parser.parse_args()

    mpl = inspect_matplotlib()
    renderers = detect_renderers()
    report = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "matplotlib": mpl,
        "svg_renderers": renderers,
        "recommended_renderer": next(
            (name for name, path in renderers.items() if path), None
        ),
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print("=== Paper Figure Craft: Environment Audit ===")
    print(f"Python    : {report['python']} ({report['platform']})")
    if mpl["installed"]:
        print(f"Matplotlib: {mpl['version']} (OK)")
        fonts = mpl["installed_fonts"]
        for label, key in [
            ("Japanese Sans ", "ja_sans"),
            ("Japanese Serif", "ja_serif"),
            ("Chinese Sans  ", "zh_sans"),
            ("Chinese Serif ", "zh_serif"),
            ("Latin Academic", "latin"),
        ]:
            vals = fonts.get(key, [])  # type: ignore[union-attr]
            status = ", ".join(vals) if vals else "(none found)"
            print(f"  {label}: {status}")
    else:
        print(f"Matplotlib: NOT INSTALLED ({mpl.get('error', 'missing')})")

    print("\nSVG -> 3x PNG Renderers:")
    for name, path in renderers.items():
        mark = path if path else "(not found)"
        print(f"  {name:<13}: {mark}")

    if report["recommended_renderer"]:
        print(f"\nRecommended Renderer: {report['recommended_renderer']}")
    else:
        print(
            "\nWARNING: No headless browser (Edge/Chrome), cairosvg, inkscape, or rsvg-convert detected."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
