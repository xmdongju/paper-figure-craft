# Anti-AI Aesthetics: Eliminating Infographic & Slide-Deck Smell

Human-authored academic figures look calm, sparse, and structurally tailored to one question. LLM-generated figures give themselves away immediately through predictable visual clutter. Use this reference to diagnose and strip every AI tell before rendering.

---

## 1. The 8 Dead-Giveaway "AI Chart" Tells vs. Publication Fixes

| # | AI Infographic Anti-Pattern (REJECT) | Real Academic Publication Standard (DO THIS) |
|---|---|---|
| 1 | **Gray/pastel summary cards** (`rect fill="#FAFAFA"` with 3–5 `・` bullet sentences tucked under a chart) | **Zero prose boxes inside figures.** Put analytical commentary in the manuscript body and concise source attribution in a 9 pt note below the caption. |
| 2 | **Identical poster frames across every figure** (e.g., all 6 figures stamped as `880px` wide with top/bottom black rules and a gray center divider) | **Content-driven geometry.** Compact mechanisms (`740×195`) stay slim; cross-sections (`760×236`) stay airy; quantitative charts come natively from Matplotlib (`8.8" × 3.0"`). |
| 3 | **Pastel boxes, rounded shadows, colored pills, gradient fills** | **Monochrome print discipline** (`#111111`, `#444444`, `#777777`, `#BBBBBB`, `#FFFFFF`) or restrained Okabe-Ito accents; crisp thin `0.8–1.2px` strokes, zero drop shadows. |
| 4 | **Decorative glyphs & callout banners** (`▼`, `●`, `※`, `◀ 阻害 / 促進 ▶`, `空間帰結：...`, `結論：...`) | **Pure data + plain typography.** Let direction, sign (`+14` vs `-18`), and clean panel headers speak without visual shouting. |
| 5 | **Two-line subtitles explaining every panel** + duplicated figure titles inside the SVG | **One crisp panel header** like `(a) 行政等級別・平均城区人口（2012年）`. Never put `図1　...` inside the SVG — the manuscript caption owns the figure number and title. |
| 6 | **Hand-coded SVG bar charts or timelines** (fake ticks, unequal time intervals spaced equally, crooked alignments) | **Always render quantitative data in Matplotlib / R.** True coordinate scales, real minor/major ticks, automatic axis padding. |
| 7 | **10+ `[n]` citation brackets scattered across bullets inside the drawing** | **Clean drawing canvas.** Keep the graphic free of citation clutter; list exact sources (`著者[n](p.x)`) once in the small source line beneath the caption. |
| 8 | **Semi-transparent masks (`fill-opacity="0.9"`) over dashed lines** | **100% opaque `#FFFFFF` masks** (`bbox=dict(facecolor="white", edgecolor="none", pad=0.6)` in Matplotlib, or solid `<rect fill="#FFFFFF"/>` in SVG), or stop vertical border lines strictly above horizontal boxes. |

---

## 2. Track A (Matplotlib Quantitative Plots) Visual Recipe

Drawn from `garrettj403/SciencePlots`, Nicolas Rougier's *Scientific Visualization: Python + Matplotlib*, and *Nature/Chirigaku Hyoron* conventions:

1. **L-shaped axes (`despine`)**: Always hide `top` and `right` spines for bar, line, scatter, and diverging plots (`left=False` for horizontal stem timelines).
2. **Direct data labeling > legends**: Write numeric values cleanly right beside bars (`v + offset`) or above/below line vertices (`ax.annotate(..., textcoords="offset points")`). Eliminate legend boxes whenever direct labels fit cleanly.
3. **Monochrome hierarchy without harsh hatch clutter**:
   - Emphasize primary series with `#222222` solid fill; secondary series with `#555555` / `#777777` / `#BBBBBB` + crisp `#222222` `0.6pt` edge.
   - For diverging bars (positive vs. negative effects), use **solid `#222222` for positive** and **hollow `#FFFFFF` with `#111111` `0.9pt` border for negative** — classic economics/ecology journal standard that prints razor-sharp on any B&W laser printer.
4. **Prevent reference-line collisions**: Whenever a vertical mean/zero dashed line crosses a data label, draw the dashed line at `zorder=2` and the text at `zorder=5` with `bbox=dict(facecolor="white", edgecolor="none", pad=0.6)`.
5. **Prevent clustered timeline collisions**: When dates cluster tightly (e.g., 1966, 1967, 1968), alternate above/below the horizontal axis and use **3-point bent leader lines** (`[yr, yr, tx]`, `[0, mid_y, ty]`) with multi-line wrapped labels.

---

## 3. Track B (Conceptual / Textbook Redraw SVGs) Visual Recipe

Modeled on Japanese scholarly monographs (*Kodansha Gendai Shinsho*, *Iwanami*) and Adobe Illustrator journal plates:

1. **The 70% Text-Cut Test**: After drafting a schematic, delete every phrase that already appears in the prose or table. Keep at most **2–3 short lines per box** (≤ 12 CJK chars or 4 English words per line).
2. **Generous whitespace**: Target ≥ 45% empty white canvas. Never squeeze text within 6 px of a rectangle border.
3. **Cartographic & logical accuracy over symmetry**: If an administrative boundary (`中部｜東部界`) cuts awkwardly across geographic or cultural regions, draw a **stepped/dogleg dashed boundary** with explicit region tags (`〔中〕` / `〔東〕`) rather than a misleading straight vertical line that puts places on the wrong side!
4. **No redundant boxes around everything**: Use open axes, clean curves, and light dashed regions (`stroke-dasharray="4,3"`) instead of heavy solid borders around every text block.
5. **Clear arrow clearance**: Never place a label `<rect>` over the tip/base of a `<marker>` arrowhead; place arrow labels cleanly beside or above the shaft with ≥ 6 px clearance.
