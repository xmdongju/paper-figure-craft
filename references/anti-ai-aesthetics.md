# Anti-AI Aesthetics: Eliminating Infographic & Slide-Deck Smell

Human-authored academic figures look calm, sparse, and structurally tailored to one question. LLM-generated figures give themselves away immediately through predictable visual clutter, slide-deck typography, and cookie-cutter card grids. Use this reference to diagnose and strip every AI tell before rendering.

---

## 1. The 13 Dead-Giveaway "AI Chart" Tells vs. Publication Fixes

| # | AI Infographic / Slide-Deck Anti-Pattern (REJECT) | Real Academic Publication Standard (DO THIS) |
|---|---|---|
| 1 | **Gray/pastel summary cards** (`rect fill="#FAFAFA"` with 3–5 `・` bullet sentences tucked under a chart) | **Zero prose boxes inside figures.** Put analytical commentary in the manuscript body and concise source attribution in an 8–9 pt note below the caption. |
| 2 | **Identical poster frames across every figure** (e.g., all 6 figures stamped as `880px` wide with top/bottom black rules and a gray center divider) | **Content-driven geometry.** Compact mechanisms (`740×195`) stay slim; cross-sections (`760×236`) stay airy; quantitative charts come natively from Matplotlib (`5.8" × 3.2"` or `8.8" × 3.2"`). |
| 3 | **Pastel boxes, rounded shadows, colored pills, gradient fills, harsh thick borders on gray fills** | **Verbatim `K-Dense-AI` `OKABE_ITO_ON_WHITE` or monochrome grayscale** (`#0072B2`, `#D55E00`, `#009E73`, `#CC79A7`, `#000000` + `#555555`/`#888888`/`#D9D9D9`/`#EFEFEF` on pure `#FFFFFF`); crisp thin `0.65–1.0 pt` strokes, zero drop shadows or gradients. |
| 4 | **Decorative glyphs & callout banners** (`▼`, `●`, `※`, `◀ 阻害 / 促進 ▶`, `空間帰結：...`, `結論：...`) | **Pure data + plain typography.** Let direction, sign (`+14` vs `-18`), and clean panel headers speak without visual shouting. |
| 5 | **Two-line subtitles explaining every panel** + duplicated figure titles inside the SVG | **One crisp panel header** like `(a) 东亚家族企业控制权集中度` (`loc='left'`). Never put `図1　...` / `图1 ...` inside the graphic — the manuscript caption owns the figure number and title. |
| 6 | **Hand-coded SVG bar charts or timelines** (fake ticks, unequal time intervals spaced equally, crooked alignments) | **Always render quantitative data in Matplotlib / R.** True coordinate scales, real minor/major ticks, automatic axis padding. |
| 7 | **10+ `[n]` citation brackets scattered across bullets inside the drawing** | **Clean drawing canvas.** Keep the graphic free of citation clutter; list exact sources (`著者[n](p.x)` / `Author et al. (Year)`) once in the small source line beneath the caption. |
| 8 | **Semi-transparent masks (`fill-opacity="0.9"`) over dashed lines** | **100% opaque `#FFFFFF` masks** (`bbox=dict(facecolor="white", edgecolor="none", pad=0.6)` in Matplotlib, or solid `<rect fill="#FFFFFF"/>` in SVG), or stop vertical border lines strictly above horizontal boxes. |
| 9 | **`Microsoft YaHei` / slide-deck bold sans-serif on scholarly serif paper figures** | **Economics / Accounting / Management / Social Science default (`econ-mgmt-serif` route):** pair `Times New Roman` (English/numbers) + `思源宋体` (`Noto Serif SC` / `Source Han Serif SC`, fallback `SimSun`) in **regular weight**, reserving subtle bold ONLY for `(a)`/`(b)` panel headers. (Use sans-serif only when targeting *Nature/Science* or Japanese geography conventions.) |
| 10 | **Rounded-corner symmetrical multi-card AI flowcharts (`rx >= 3` neat 2-line boxes in symmetrical rows)** | **Sharp architectural swimlanes / control-gate line art.** Use crisp rectangular nodes (`rx="0"`–`"1"`), horizontal/vertical governance swimlanes, explicit approval/control gates, and open typographic edge annotations instead of rounded slide cards. |
| 11 | **Internal `注：` / `出典：` / `Note:` / `Source:` footers embedded inside the drawing canvas** | **Source note strictly below the caption.** When the manuscript caption or slide footer already carries provenance/scope notes, never trap a `注：...` or `Source:...` memo footer inside the figure canvas. |
| 12 | **Redundant double-labeling (legend box + full series-name callouts)** | **Pick ONE labeling mechanism.** Prefer direct end-of-line or on-point series labels with the legend removed (`ax.legend()` omitted); use a frameless legend ONLY when direct labels would collide, and never repeat full series names in both places. |
| 13 | **Pastel-tinted multi-color cards & thick colored top accent strips** (e.g., light blue/green/pink boxes with 4–6 px colored header bars + floating sub-tags beneath boxes) | **Pure `#FFFFFF` TikZ / Kodansha line-art nodes.** Keep EVERY Track B box `fill="#FFFFFF"` with crisp `0.9–1.0 px` `#000000` borders (use a crisp `#D55E00` or `#0072B2` outline — never tinted fill — at most for ONE focal box). Never dangle orphan category tags below flow cards. |

---

## 2. Track A (Matplotlib Quantitative Plots) Visual Recipe

Drawn from `K-Dense-AI/scientific-agent-skills` (`publication.mplstyle`, `color_palettes.py`), `garrettj403/SciencePlots`, Nicolas Rougier's *Scientific Visualization: Python + Matplotlib*, *Nature* Research Figure Guide, and *JFE / JCF / 经济研究 / 管理世界* conventions:

1. **Choose the right style preset for the venue**:
   - **Economics / Accounting / Management / Social Science default**: [resources/econ-mgmt-serif-cjk.mplstyle](../resources/econ-mgmt-serif-cjk.mplstyle) (`#FFFFFF` background, `Times New Roman` + `Noto Serif SC`/`Source Han Serif SC`/`SimSun`, `STIX` math, `8.5–9.5 pt` regular print scale, inward ticks, `0.65 pt` `#000000` L-shaped spines, `axes.grid: False` by default, verbatim `OKABE_ITO_ON_WHITE` cycle `0072B2, D55E00, 009E73, CC79A7, 000000` + linestyle cycle, `savefig.dpi: 600`).
   - **B&W laser-print / Japanese geography**: [resources/academic-mono-cjk.mplstyle](../resources/academic-mono-cjk.mplstyle).
   - **CNS / STEM color journals**: [resources/nature-clean.mplstyle](../resources/nature-clean.mplstyle).
2. **Replace chunky vertical bars with Cleveland dot plots & coefficient dot-and-CI plots**:
   - For **2–9 category comparisons** (e.g., cross-country concentration, board shares, group metrics), **avoid giant chunky vertical bars** that waste ink and exaggerate small category counts. Use a **Cleveland dot plot** or slim horizontal lollipop plot sorted meaningfully, or slim bars (`width=0.45–0.58`) strictly when proportional filled magnitude from `0` is essential.
   - For **regression estimates, event-study dynamics, or heterogeneity tests**, plot **dot-and-CI whiskers** (point marker + 90%/95% error bars + dashed `0` reference line) with explicit `n` and clustering/SE notes below the caption.
3. **L-shaped axes (`despine`) & restrained gridlines**:
   - Always hide `top` and `right` spines (`left=False` for clean horizontal stem timelines). Keep `axes.grid: False` by default (`publication.mplstyle`); add subtle horizontal/vertical leader stems (`#D9D9D9`, `0.45 pt`, `--`, `axisbelow=True`) only when tracing values in Cleveland dot plots or wide panels.
4. **No double-labeling (direct labels OR frameless legend)**:
   - Write numeric values or series names directly beside bars/dots/line endpoints (`ax.annotate(..., textcoords="offset points")`), and **remove the legend box** once direct labels carry the series identity. Never display both a legend box AND full series-name callouts simultaneously.
5. **Verbatim `OKABE_ITO_ON_WHITE` & grayscale/hollow hierarchy**:
   - Never invent ad-hoc marketing hexes. Use verbatim `OKABE_ITO_ON_WHITE` (`#0072B2` Blue, `#D55E00` Vermillion, `#009E73` Bluish Green, `#CC79A7` Reddish Purple, `#000000` Black) paired with distinct linestyles (`-`, `--`, `-.`, `:`) and markers (`o`, `s`, `^`, `D`), using **solid `#0072B2` vs hollow `#FFFFFF` with `#000000` edge** (or pure `#EFEFEF`/`#666666`) for secondary comparators.
6. **Prevent reference-line & timeline collisions**:
   - Draw dashed zero/mean lines at `zorder=2` and text annotations at `zorder=5` with opaque `bbox=dict(facecolor="white", edgecolor="none", pad=0.6)`.
   - On dense timelines, alternate labels above/below the horizontal axis with **3-point bent leader lines** (`[yr, yr, tx]`, `[0, mid_y, ty]`).

---

## 3. Track B (Conceptual / Mechanism / Institutional SVGs) Visual Recipe

Modeled on LaTeX `TikZ` schematics, *Journal of Accounting Research* architecture plates, and Japanese scholarly monographs (*Iwanami* / *Kodansha*):

1. **Pure `#FFFFFF` TikZ / Kodansha Line Art (NO Pastel Cards or Colored Top Bars)**:
   - Every node box MUST use `fill="#FFFFFF"` (`rx="0"` or `rx="1"`), thin crisp `0.9–1.0 px` `#000000` outlines, clean horizontal/vertical swimlane dividers, and explicit approval/control gates (`stroke="#000000"` solid vs. `#0072B2`/`#D55E00`/`#555555` dashed).
   - At most highlight ONE focal node or bypass path using a crisp `#D55E00` or `#0072B2` **outline/arrow** while keeping its interior pure `#FFFFFF`.
   - **Never** draw pastel-tinted cards (`#EFF6FF`, `#ECFDF5`, `#FEF2F2`, `#EBF3FA`, `#E6ECF2`, etc.), **never** stamp thick colored top accent strips (`2–10 px` header bars) across boxes, **never** draw rows of identical `rx >= 3` rounded pill-cards, and **never** dangle orphan sub-tags beneath flow boxes.
2. **The 70% Text-Cut Test & High Whitespace**:
   - Delete every phrase that already appears in the manuscript prose or table. Keep ≤ 2–3 short lines per node (≤ 10 CJK chars or 4 English words per line) and target ≥ 45% open white canvas.
3. **Zero Internal `注：` / `Source:` Footers**:
   - Keep provenance, sample scope, and `注：` / `出典：` / `Source:` lines **outside** the SVG canvas, directly below the manuscript caption (or in the slide footer).
4. **Cartographic & logical accuracy over symmetry**:
   - If an administrative boundary (`中部｜東部界`) cuts awkwardly across geographic or cultural regions, draw a **stepped/dogleg dashed boundary** with explicit region tags (`〔中〕` / `〔東〕`) rather than a misleading straight vertical line.
5. **Clear arrow clearance & opaque masks**:
   - Never place a label `<rect>` over the tip/base of a `<marker>` arrowhead; maintain ≥ 6 px clearance and use strictly opaque `fill="#FFFFFF"` masks (`opacity="1.0"`).
