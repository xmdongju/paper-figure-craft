---
name: paper-figure-craft
description: >-
  Creates, refines, and audits publication-grade, de-AIed academic figures (vector SVG/PDF
  + 600 DPI PNG) for Chinese, Japanese, and English scholarly papers, theses, and course
  decks. Defaults to the Economics / Accounting / Management / Social Science serif standard
  (Times New Roman + Noto Serif SC / Source Han Serif SC / SimSun on pure #FFFFFF) alongside
  monochrome and Nature/Science tracks. Enforces dual-track routing (Matplotlib for
  quantitative data vs. sharp architectural line-art SVG for conceptual diagrams), anti-AI
  rules, honest data encoding, CJK academic orthography, and mandatory pixel visual QA.
---

# Paper Figure Craft

Design academic figures that look authored by a human researcher in Matplotlib/R and Illustrator — never like an LLM dashboard, slide deck, or rounded-card infographic poster.

This skill synthesizes real thesis- and journal-publishing failure modes with standards from `K-Dense-AI/scientific-agent-skills`, `SciencePlots` (`garrettj403/SciencePlots`), Nicolas Rougier's *Scientific Visualization: Python + Matplotlib* (`rougier/scientific-visualization-book`), Claus Wilke's *Fundamentals of Data Visualization*, `jiutongzhao/scientific-plotting-conventions`, `jing1312/nature-figure-skill`, `Atilaac/journalfig`, `MICS-Lab/figure_tips`, `TingxiYu/academic-figure-skill`, and the *Nature* Research Figure Guide.

---

## Economics / Accounting / Management / Social Science Default Standard

Unless the target venue specifically mandates sans-serif (*Nature/Science* or Japanese geography journals), default all quantitative figures to **[resources/econ-mgmt-serif-cjk.mplstyle](./resources/econ-mgmt-serif-cjk.mplstyle)**:

- **Typography**: Chinese in **`思源宋体`** (`Noto Serif SC` / `Source Han Serif SC`, fallback `SimSun`), English & numerals in **`Times New Roman`**, math in **`STIX`** (`mathtext.fontset: stix`, `axes.unicode_minus: False`). Keep regular weight across axes, ticks, legends, and annotations — reserve subtle bold strictly for `(a)`/`(b)` panel headers (`8.5–9.5 pt` print scale).
  - *Matplotlib critical rule*: Always set the ordered font chain directly on `font.family` (not `font.family: serif` alone) so Latin/numbers render in `Times New Roman` and CJK glyphs fall back cleanly to `Noto Serif SC` / `SimSun` without tofu boxes.
- **Canvas, Axes & Palette**: Pure white **`#FFFFFF`** background; inward ticks (`xtick.direction: in`, `ytick.direction: in`, `SciencePlots`); `0.65 pt` `#000000` L-shaped spines (`top=False, right=False`, `K-Dense-AI publication.mplstyle`); `axes.grid: False` by default (optional subtle `#D9D9D9`, `0.45 pt`, `--` leader stems only when reading dot plots); verbatim `K-Dense-AI` **`OKABE_ITO_ON_WHITE`** colorblind-safe cycle (`#0072B2`, `#D55E00`, `#009E73`, `#CC79A7`, `#000000`) paired with redundant linestyles (`-`, `--`, `-.`, `:`, dash-dot-dot) and pure neutral grayscale (`#555555`, `#888888`, `#D9D9D9`, `#EFEFEF`) or hollow `#FFFFFF` for unhighlighted comparators. (Alternative `SciencePlots`/Tol palettes documented in [references/honest-encoding-and-cjk.md](./references/honest-encoding-and-cjk.md).)
- **Chart Selection**: Prefer **regression coefficient dot-and-CI plots** (point + 90%/95% CI whisker + zero line) for empirical estimates and **Cleveland dot plots / slim lollipops** for 2–9 category comparisons — avoid giant chunky vertical bars when dot plots convey values with higher data-ink efficiency.
- **Export Triad & Reproducibility**: Export **`SVG + PDF + 600 DPI PNG`** (`savefig.dpi: 600`, `svg.fonttype: path`, `pdf.fonttype: 42`, `ps.fonttype: 42`). Retain clean, reproducible plotting scripts alongside verified raw/cleaned datasets (running `python -B`, keeping scratch previews in temp folders with zero `__pycache__` clutter).
- **Source Note Outside Canvas**: Place concise `资料来源：` / `出典：` / `Source:` and scope/denominator notes strictly **below the manuscript caption** (`8–9 pt` / `小五号`) or in the slide footer — never inside the drawing canvas.

---

## Core Non-Negotiable Rules (The Anti-AI Iron Laws)

1. **Dual-Track Engine Routing — NEVER hand-code data charts in raw SVG**:
   - **Track A (Quantitative Data)** — regression dot-and-CI plots, Cleveland dot plots, line/event-study series, diverging marginal-effect plots, scatter/box/bar charts, timelines with real dates → **ALWAYS use `matplotlib` (or R/ggplot2)** exported as vector SVG + PDF + 600 DPI PNG. Never fake axes or tick spacing in raw SVG.
   - **Track B (Conceptual / Mechanism / Institutional Line Art)** — governance control-gate architectures, 2×2 matrices, cross-section profiles, institutional swimlanes, progressive timelines → **Pure `#FFFFFF` LaTeX TikZ / Kodansha line-art SVG** (`rx="0"`–`"1"`, `#000000` outlines, zero pastel tinted cards, zero thick colored top accent strips, zero rounded multi-card AI flowcharts).
2. **Ban All "AI Infographic" & "Slide-Deck" Artifacts** (see [references/anti-ai-aesthetics.md](./references/anti-ai-aesthetics.md)):
   - **NO pastel-tinted multi-color cards or thick colored top accent strips** in Track B diagrams — enforce pure `#FFFFFF` TikZ/Kodansha line-art nodes with crisp `#000000` outlines (use `#D55E00` or `#0072B2` crisp outline — never tinted fill — for at most one focal node, and delete floating tags dangling under flow cards).
   - **NO `Microsoft YaHei` / slide-deck bold sans-serif** on scholarly serif paper figures (`econ-mgmt-serif` route).
   - **NO rounded-corner symmetrical multi-card AI flowcharts** (`rx >= 3` neat 2-line boxes in rows) in Track B conceptual/process schematics — use sharp architectural swimlanes and control-gate line art instead.
   - **NO internal `注：` / `出典：` / `Note:` / `Source:` footers** embedded inside the figure canvas when the caption or slide footer already carries provenance notes.
   - **NO redundant double-labeling**: never display **both** a legend box **and** full series-name text callouts for the same series — pick one (prefer direct labels without a legend).
   - **NO** gray/pastel bullet-point summary boxes (`#FAFAFA` cards with `・` lists), repetitive identical poster frames across figures, decorative glyphs (`▼`, `●`, `※`, `◀▶`, emoji), two-line panel subtitles, duplicated figure titles (`图1` / `図1`), or scattered `[n]` tags inside the drawing.
3. **One Figure, One Message — High Whitespace**:
   - Cut text inside conceptual diagrams to short noun phrases (≤ 6–10 CJK chars or 2–4 English words per node). If a sentence belongs in the prose or table, delete it from the figure.
   - Never duplicate a table's full numbers inside an adjacent figure; let the figure show spatial/structural contrast and the table carry exact cross-section metrics.
4. **Honest Encoding First** (see [references/honest-encoding-and-cjk.md](./references/honest-encoding-and-cjk.md)):
   - Bar/area charts MUST start strictly at zero (proportional ink principle).
   - Time-series X-axes MUST be strictly linear; **time windows and comparison baselines** MUST be unified across comparator groups.
   - State explicit units, denominators, sample sizes (`n`), and uncertainty (90%/95% CI, SE, weighting, winsorization); never mix incompatible denominators on one axis.
   - Distinguish series redundantly for grayscale/B&W print & colorblind readers (muted hue/luminance + linestyle + marker/hollow vs. filled face).
   - Never silently connect missing observations, fabricate precision (`.0` on integer sources), or invert numerator/denominator.
5. **Print Dimensions at Creation Time**:
   - Set exact physical `figsize` in inches/mm BEFORE plotting — never create an arbitrary screen-sized chart and shrink it later (see [references/journal-dimensions.md](./references/journal-dimensions.md)).
   - Choose the preset matching the venue: `econ-mgmt-serif-cjk.mplstyle` (default scholarly serif + 600 DPI), `academic-mono-cjk.mplstyle` (strict B&W sans-serif laser print / Japanese geography), or `nature-clean.mplstyle` (CNS / STEM color journals).
6. **Academic Orthography & Caption Norms**:
   - Never use student-memo wording (`教科書`, `教材`, `再描画`, `本レポート`, `作业`) inside figure titles or labels; cite author + work cleanly in the source note below the caption.
   - Audit every character for target-language purity (zero Simplified Chinese leaking into Japanese shinjitai such as `效→効`, `成效→成果`, zero false-friend calques).
   - Follow **Table Above / Figure Below (`表上・図下`)**, keep figure + caption + source note bound together (`keep_with_next`), and enforce **strict citation monotonicity** across prose + figures combined.
7. **Mandatory High-DPI Pixel Visual QA — Never Deliver Uninspected Figures**:
   - Every generated Track A figure (`600 DPI` PNG) and every Track B SVG (`3x` PNG via `scripts/render_and_audit_svg.py --scale 3`) MUST be **visually inspected pixel-by-pixel** for tofu glyphs, label clipping, line bleed-through, axis/curve collisions, and margin balance before delivery.

---

## 6-Step Closed-Loop Workflow

```text
1. Triage Claim & Venue  →  2. Route Track A / B  →  3. Apply Preset & Dimensions
          ↑                                                      ↓
6. Deliver Triad + Note  ←  5. Render & Pixel QA   ←  4. Static Preflight Audit
```

### Step 1: Clarify the Claim, Venue, and Fonts
Before writing code, identify:
- **Core claim**: What single comparison, regression effect, or institutional mechanism should a reviewer grasp in 3 seconds?
- **Medium & width**: Economics/Management A4 thesis or journal (`145–162 mm`), 16:9 presentation panel (`9.6–11.5"`), *Nature/Science* (`89 mm` / `183 mm`), IEEE (`3.5"` / `7.16"`).
- **Language & fonts**: Simplified Chinese (`zh`), Japanese (`ja`), or English (`en`) — verify locally installed fonts (`Times New Roman`, `Noto Serif SC` / `Source Han Serif SC` / `SimSun`, `Yu Mincho`, etc.) first via [scripts/check_matplotlib_env.py](./scripts/check_matplotlib_env.py).

### Step 2: Route to Track A or Track B
- **Track A (Quantitative Data)** → Default to [resources/econ-mgmt-serif-cjk.mplstyle](./resources/econ-mgmt-serif-cjk.mplstyle) (or [resources/academic-mono-cjk.mplstyle](./resources/academic-mono-cjk.mplstyle) for B&W sans-serif print; [resources/nature-clean.mplstyle](./resources/nature-clean.mplstyle) for CNS color journals).
  - Always strip top & right spines (`spines["top"].set_visible(False)`, `spines["right"].set_visible(False)`).
  - Use Cleveland dot plots or regression dot-and-CI plots rather than bulky vertical bars for 2–9 category comparisons or empirical estimates.
  - Label series directly on endpoints/dots and remove the legend box (never double-label both legend + full series callouts). Wrap labels crossing dashed reference lines in opaque white `bbox=dict(facecolor="white", edgecolor="none", pad=0.6)` with `zorder=5`.
  - Keep `svg.fonttype = "path"` (or `"none"` ONLY for Illustrator post-editing with identical fonts installed) and `pdf.fonttype = 42`.
- **Track B (Conceptual / Institutional Line Art)** → Start from [resources/svg-schematic-starter.svg](./resources/svg-schematic-starter.svg).
  - Use pure `#FFFFFF` TikZ/Kodansha architectural nodes (`rx="0"`–`"1"`, `#000000` outlines), swimlanes, and control gates — zero pastel-tinted multi-color cards, zero thick colored top accent strips, zero rounded-card AI flowcharts (`rx >= 3`), zero outer frame borders, zero background bullet cards, zero internal `注：`/`Source:` footers, and opaque `#FFFFFF` `<rect>` masks behind line-crossing labels.

### Step 3: Verify Data, Baselines & Reproducibility Before Rendering
Check against the primary source BEFORE drawing:
- Verify every number, unit, denominator, unified time window, comparison baseline, sample size (`n`), and uncertainty interval.
- Verify bar lengths, dot/CI intervals, and linear axis tick spacing numerically.
- Keep reproducible Python script + clean raw dataset cleanly structured (always run `python -B` and store scratch QA files outside deliverable/vault directories).
- Ensure no figure introduces a citation `[k]` before the surrounding manuscript prose introduces `[k]`.

### Step 4: Run Automated Preflight Audit + 3x Rendering
Run [scripts/render_and_audit_svg.py](./scripts/render_and_audit_svg.py) on every target SVG:

```bash
python -B scripts/render_and_audit_svg.py path/to/figures/ --lang zh --out-dir /tmp/fig_qa --scale 3
```

The script automatically:
- Parses `viewBox` and `matplotlib` `pt` dimensions (`pt × 96/72` → CSS px) cleanly.
- Flags AI-infographic & slide-deck smells (gray `#FAFAFA` summary boxes, pastel-tinted card fills, thick colored top accent strips, bullet lists `・`, decorative symbols `▼/●/※`, student-memo words `教科書/教材/再描画`, internal `注：`/`出典：`/`Source:` canvas footers, excessive `rx >= 3` rounded-box flowchart density, `Microsoft YaHei` slide-deck font leaks on `--lang zh`, non-target CJK leaks, excessive text density).
- Renders 3x lossless PNG previews via headless Edge/Chromium or CairoSVG/Inkscape.

### Step 5: Mandatory Visual Pixel Inspection
Open EVERY rendered `600 DPI` / `3x` PNG and check against [references/qa-checklist.md](./references/qa-checklist.md):
- Any tofu glyphs (`□`), font mismatches, or missing minus signs? → Verify `font.family` list and `axes.unicode_minus: False`.
- Any text touching or crossing a border, curve, dot/whisker, axis, or arrowhead? → Fix coordinates, widen padding, or add opaque `#FFFFFF` mask (`opacity="1.0"`).
- Any legend + callout duplication or clustered labels colliding? → Remove redundant legend or use staggered heights + bent leader lines.
- Re-render and re-inspect synchronously after EVERY fix. Never skip re-verification.

### Step 6: Deliver Triad (`SVG + PDF + 600 DPI PNG`) + Manuscript Note
- Save master vector **`.svg`**, publication vector **`.pdf`**, and default **`600 DPI` `.png`** cleanly alongside reproducible script & source data.
- Place caption **below** the figure (`**図N　...**` / `**图N ...**` / `**Figure N.**`) and **above** any table (`表上・図下`).
- Place concise provenance, denominator & scope note (`资料来源：` / `出典：` / `Source:`) directly **under the caption** in `8–9 pt` (`小五号`) — never inside the figure canvas.
- When embedding into Word `.docx` / `.pptx`, embed the crisp `600 DPI` PNG (or `3x` SVG render) and bind image + caption + source note with `keep_with_next=True`.

---

## Reference Library (Load On Demand)

- [references/anti-ai-aesthetics.md](./references/anti-ai-aesthetics.md) — Concrete Before/After patterns for eliminating LLM infographic, rounded-card flowchart, slide-deck font, internal footer, and double-labeling smells.
- [references/honest-encoding-and-cjk.md](./references/honest-encoding-and-cjk.md) — Data-integrity & reproducibility guardrails, `Times New Roman` + `思源宋体` (`Noto Serif SC`) Matplotlib fallback, Japanese shinjitai vs. Simplified Chinese hygiene, and calque avoidance.
- [references/journal-dimensions.md](./references/journal-dimensions.md) — Exact print column widths, `SVG + PDF + 600 DPI PNG` export rules, typography scales, and three-line table specs (*JFE/JCF*, Chinese Econ/Mgmt A4 theses, *Nature*, *Science*, *IEEE*, Japanese geography journals).
- [references/qa-checklist.md](./references/qa-checklist.md) — 4-pass pre-submission QA checklist (Data & Reproducibility, Anti-AI & Serif Readiness, Orthography & Sync, High-DPI Pixel Verification).
