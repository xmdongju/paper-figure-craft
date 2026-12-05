---
name: paper-figure-craft
description: >-
  Creates, refines, and audits publication-grade, de-AIed academic figures (monochrome
  or restrained color vector SVG/PDF) for Chinese, Japanese, and English scholarly papers,
  theses, and course reports. Use when the user asks to design, redraw, polish, de-AI,
  or inspect paper figures, textbook diagrams, Matplotlib statistical plots, or clean SVG
  schematics. Enforces dual-track routing (Matplotlib for quantitative data vs. minimal
  line-art SVG for conceptual/textbook diagrams), anti-infographic rules, honest data
  encoding, CJK academic orthography, and mandatory 3x pixel visual QA.
---

# Paper Figure Craft

Design academic figures that look authored by a human researcher in Matplotlib/R and Illustrator — never like an LLM dashboard, slide deck, or infographic poster.

This skill synthesizes real thesis-publishing failure modes with battle-tested standards from `SciencePlots`, Nicolas Rougier's *Scientific Visualization: Python + Matplotlib*, Claus Wilke's *Fundamentals of Data Visualization*, `K-Dense-AI/claude-scientific-skills`, and `TingxiYu/academic-figure-skill`.

---

## Core Non-Negotiable Rules (The Anti-AI Iron Laws)

1. **Dual-Track Engine Routing — NEVER hand-code data charts in raw SVG**:
   - **Track A (Quantitative Data)** — bar charts, line/time-series plots, diverging marginal-effect bars, scatter/box/violin plots, timelines with real dates → **ALWAYS use `matplotlib` (or R/ggplot2)** exported as vector SVG/PDF. Never fake axes or tick spacing by hand in raw SVG.
   - **Track B (Conceptual / Mechanism / Textbook Redraw)** — 2×2 matrices, cross-section profiles, institutional interaction schematics, spatial diffusion / dialect-wave models → **Pure high-whitespace vector line-art SVG** (Illustrator/Kodansha/Iwanami style).
2. **Ban All "AI Infographic" Artifacts** (see [references/anti-ai-aesthetics.md](./references/anti-ai-aesthetics.md)):
   - **NO** gray/pastel bullet-point summary boxes (`#FAFAFA` cards with `・` lists) stuffed underneath or beside plots.
   - **NO** repetitive identical-width "poster frames" (top/bottom full-width black bars + two-column `(a) | (b)` cards on every figure). Vary aspect ratio and height naturally to fit each figure's content.
   - **NO** decorative symbols (`▼`, `●`, `※`, `◀▶`, emoji badges), no two-line subtitles under panel titles, no "Conclusion:" / "Key Takeaway:" callout boxes inside the figure, and no figure titles duplicated inside the graphic (the caption belongs in the manuscript!).
   - **NO** scattered `[n]` citation tags plastered on every label inside a drawing. Put one concise source note (`出典：` / `资料来源：` / `Source:`) below the figure caption in the manuscript (`小五号 / 8–9 pt`).
3. **One Figure, One Message — High Whitespace**:
   - Cut text inside conceptual diagrams to short noun phrases (≤ 6–10 CJK chars or 2–4 English words per node). If a sentence belongs in the prose or table, delete it from the figure.
   - Never duplicate a table's full numbers inside an adjacent figure; let the figure show spatial/structural shape and the table carry exact cross-section metrics.
4. **Honest Encoding First** (see [references/honest-encoding-and-cjk.md](./references/honest-encoding-and-cjk.md)):
   - Bar/area charts MUST start at zero (proportional ink principle).
   - Time-series X-axes MUST be strictly linear (never space unequal year gaps equally, e.g., 2010–2015–2018–2020–2023).
   - Never mix incompatible denominators on one axis without a clear visual break and explicit label.
   - Distinguish series redundantly for grayscale/B&W print & colorblind readers (shade/color + linestyle + marker/edge).
   - Never silently connect missing observations, fabricate precision (`.0` on integer sources), or invert numerator/denominator.
5. **Print Dimensions at Creation Time**:
   - Set exact physical `figsize` in inches/mm BEFORE plotting — never create an arbitrary screen-sized chart and shrink it later (see [references/journal-dimensions.md](./references/journal-dimensions.md)).
   - Default to **pure monochrome grayscale** (`#111111`, `#444444`, `#777777`, `#BBBBBB`, `#FFFFFF` with crisp edges) for courses/theses printed on B&W laser printers; use restrained colorblind-safe Okabe-Ito palettes only when color print/digital delivery is confirmed.
6. **Academic Orthography & Caption Norms**:
   - Never use student-memo wording (`教科書`, `教材`, `再描画`, `本レポート`, `作业`) inside figure titles or labels; cite author + work cleanly in the source note (`〜に基づき作図` / `〜に基づき筆者作成`).
   - Audit every character for target-language purity (e.g., zero Simplified Chinese leaking into Japanese shinjitai such as `效→効`, `成效→成果`, zero false-friend calques).
   - Follow **Table Above / Figure Below (`表上・図下`)**, keep figure + caption + source note bound together (`keep_with_next`), and enforce **strict citation monotonicity** across prose + figures combined.
7. **Mandatory 3x Pixel Visual QA — Never Deliver Uninspected Figures**:
   - Every generated or edited SVG MUST be rendered to high-DPI PNG (`3x` scale, converting `matplotlib` `pt` units via `× 96/72`) and **visually inspected pixel-by-pixel** for label clipping, line bleed-through, axis/curve collisions, and margin balance before delivery.

---

## 6-Step Closed-Loop Workflow

```text
1. Triage Intent & Data  →  2. Route Track A / B  →  3. Apply Preset & Dimensions
          ↑                                                      ↓
6. Deliver + Source Note  ←  5. Render 3x PNG & Visual QA  ←  4. Static Preflight Audit
```

### Step 1: Clarify the Claim and Audience
Before writing code, identify:
- **Core claim**: What single comparison, mechanism, or structural pattern should a reviewer grasp in 3 seconds?
- **Medium & width**: A4 thesis/report (`150–160 mm`), *Nature/Science* single (`89 mm`) or double (`183 mm`) column, IEEE (`3.5"` / `7.16"`), B&W laser print vs. color digital.
- **Language & script**: Japanese (`ja`), Simplified Chinese (`zh`), or English (`en`) — check locally installed fonts first via [scripts/check_matplotlib_env.py](./scripts/check_matplotlib_env.py).

### Step 2: Route to Track A or Track B
- **Track A (Quantitative Data)** → Copy and adapt [resources/academic-mono-cjk.mplstyle](./resources/academic-mono-cjk.mplstyle) (for B&W/CJK academic print) or [resources/nature-clean.mplstyle](./resources/nature-clean.mplstyle) (for color journals).
  - Always strip top & right spines (`spines["top"].set_visible(False)`, `spines["right"].set_visible(False)`).
  - Put data labels directly on bars/points rather than cramped legends; wrap labels crossing dashed reference lines in white `bbox=dict(facecolor="white", edgecolor="none", pad=0.6)` with `zorder=5`.
  - For cross-platform CJK glyph fidelity in SVG, set `svg.fonttype = "path"` (or `"none"` ONLY when the user explicitly requests Illustrator post-editing and has matching fonts installed).
- **Track B (Conceptual / Textbook Redraw)** → Start from [resources/svg-schematic-starter.svg](./resources/svg-schematic-starter.svg).
  - Keep `<rect>` nodes sparse (1–3 short lines max), zero outer frame borders, zero background bullet cards, explicit white `<rect>` masks behind any label crossing an axis/line, and accurate cartographic/boundary logic (e.g., stepped dashed boundaries when administrative borders do not align with natural/cultural zones).

### Step 3: Verify Data & Proportions Before Rendering
Check against the primary source BEFORE drawing:
- Verify every number, unit, denominator, time window, and sample size (`n`).
- Verify bar lengths, scatter positions, and linear axis tick spacing numerically.
- Ensure no figure introduces a citation `[k]` before the surrounding manuscript prose introduces `[k]`.

### Step 4: Run Automated Preflight Audit + 3x Rendering
Run [scripts/render_and_audit_svg.py](./scripts/render_and_audit_svg.py) on every target SVG:

```bash
python -B scripts/render_and_audit_svg.py path/to/figures/ --lang ja --out-dir /tmp/fig_qa --scale 3
```

The script automatically:
- Parses `viewBox` and `matplotlib` `pt` dimensions (`pt × 96/72` → CSS px) cleanly.
- Flags AI-infographic smells (gray `#FAFAFA` summary boxes, bullet lists `・`, decorative symbols `▼/●/※`, student-memo words `教科書/教材/再描画`, excessive text density, non-target CJK leaks, raw internal memo strings).
- Renders 3x lossless PNG previews via headless Edge/Chromium or CairoSVG/Inkscape.

### Step 5: Mandatory Visual Pixel Inspection
Open EVERY rendered 3x PNG and check against [references/qa-checklist.md](./references/qa-checklist.md):
- Any text touching or crossing a border, curve, axis, or arrowhead? → Fix coordinates, widen padding, or add opaque white mask (`fill="#FFFFFF"` with `opacity="1.0"`, never translucent `0.9` over dashed lines!).
- Any cluster of labels colliding (e.g., close dates on a timeline)? → Use staggered heights + clean bent leader lines.
- Still feels slightly "dashboard-like" or cramped? → Cut 30% of remaining words and move explanation into prose/caption.
- Re-render and re-inspect after EVERY fix. Never skip re-verification.

### Step 6: Deliver with Manuscript Integration
- Save clean vector `.svg` (and `.pdf` if submitting to LaTeX/journals).
- Place caption **below** the figure (`**図N　...**` / `**图N ...**` / `**Figure N.**`) and **above** any table (`表上・図下`).
- Place concise source & methodological scope note directly under the caption in `8–9 pt` (`小五号`).
- When embedding into Word `.docx`, convert SVG at `3x` DPI (`~400+ DPI` at print width) and bind image + caption + source note with `keep_with_next=True`.

---

## Reference Library (Load On Demand)

- [references/anti-ai-aesthetics.md](./references/anti-ai-aesthetics.md) — Concrete Before/After patterns for eliminating LLM infographic smell in both quantitative plots and conceptual diagrams.
- [references/honest-encoding-and-cjk.md](./references/honest-encoding-and-cjk.md) — Data-integrity guardrails (Wilke / K-Dense), CJK font pairing (`Yu Mincho` / `SimSun` / `Times New Roman`), Japanese shinjitai vs. Simplified Chinese hygiene, and calque avoidance.
- [references/journal-dimensions.md](./references/journal-dimensions.md) — Exact print column widths, DPI, typography scales, and three-line table specs (*Nature*, *Science*, *IEEE*, Chinese/XMU A4 thesis, Japanese geography journals).
- [references/qa-checklist.md](./references/qa-checklist.md) — 4-pass pre-submission QA checklist (Data Integrity, Anti-AI Aesthetics, Orthography & Citation Alignment, 3x Pixel Verification).
