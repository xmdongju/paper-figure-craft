# Honest Data Encoding, Typography & CJK Academic Orthography

Synthesized from Claus Wilke's *Fundamentals of Data Visualization*, `K-Dense-AI/scientific-agent-skills`, `jiutongzhao/scientific-plotting-conventions`, Japanese geography journal norms (*Chirigaku Hyoron* / *Jinbun Chiri*), and Chinese Economics/Management/Accounting journal & thesis norms (*经济研究* / *管理世界* / *JFE* / GB/T 7714).

---

## 1. Honest Encoding & Reproducibility Guardrails (Data Integrity Before Aesthetics)

1. **Proportional Ink (Zero Baseline)**:
   - All bar charts and filled area charts MUST start strictly at `0`. Only regression dot-and-CI plots, Cleveland dot plots, line charts, or slope graphs may use a nonzero baseline when appropriate (and must note breaks/scales clearly).
   - For 2–9 category comparisons, prefer **Cleveland dot plots** or **regression dot-and-CI plots** over chunky vertical bars so small category counts do not inflate visual ink.
2. **Strictly Linear Quantitative & Time Axes**:
   - On any time-series line chart, X coordinates MUST be linear in real time (e.g., `2010, 2015, 2018, 2020, 2023` must have gaps proportional to `5 : 3 : 2 : 3`). Placing irregular survey years at equal horizontal intervals distorts slopes by 2×+ and is a **P0** error.
3. **Unified Time Windows & Comparison Baselines**:
   - Keep pre/post horizons, benchmark indices (e.g., `value-weighted market index`), winsorization bounds (`5%` winsorized), and event-time anchors (`Month 0 = Jan of succession year`) consistent across panels and comparator groups. Never silently compare different time windows or weighting schemes as if they shared one baseline.
4. **Explicit Units, Denominators, Sample Sizes & Uncertainty**:
   - Always label exact units (`%`, `%pt` / `个百分点`, `百万元`), exact denominators (e.g., `% of listed corporate value` vs. `% of GDP`; `董事会席位占比（不含监查役）`), sample sizes (`n`), and uncertainty (90%/95% CI whiskers, SE bands, or usable sample counts where missing data reduces `n`).
   - If one figure compares two incompatible denominators (e.g., `% of corporate value` vs. `% of GDP`), split into clearly labeled facets/panels — never share an ambiguous axis.
5. **Numerator / Denominator Fidelity & No Fabricated Precision**:
   - Double-check percentages against the primary source verbatim (e.g., "36% of **all** firms" ≠ "36% of relocating firms").
   - Never add `.0` to integers reported as whole numbers in the source (`+14`, `-15`, `-18`, not `+14.0`). Distinguish relative `%` from percentage points (`%pt` / `个百分点` / `%ポイント`).
6. **Temporal & Causal Scope Honesty**:
   - Never plot an older survey or concurrent corporate disclosure (e.g., succession date coinciding with a mid-term plan or compliance sanction) to imply single-factor causal attribution. State scope boundaries cleanly in the panel label or caption note.
7. **Redundant Accessibility Encoding & Verbatim Upstream Palettes**:
   - Never rely solely on hue. Pair verbatim `K-Dense-AI` / `SciencePlots` colorblind-safe palettes with distinct linestyles (`-`, `--`, `-.`, `:`), marker shapes (`o`, `s`, `^`, `D`), or hollow `#FFFFFF` vs. filled faces so every figure prints crisply in grayscale and stays legible under deuteranopia/protanopia.
   - **NEVER invent ad-hoc marketing hexes.** Use verbatim `K-Dense-AI/scientific-agent-skills` `color_palettes.py` palettes (`#FFFFFF` background):
     - **`OKABE_ITO_ON_WHITE` (Default — Wong, *Nature Methods* 8, 441, 2011; ≥ 3:1 WCAG contrast on `#FFFFFF`)**: `['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#000000']` (Blue, Vermillion, Bluish Green, Reddish Purple, Black), paired with pure neutral grayscale `['#555555', '#888888', '#D9D9D9', '#EFEFEF']` for unhighlighted comparators.
     - **`TOL_HIGH_CONTRAST` (2–3 high-contrast series)**: `['#004488', '#DDAA33', '#BB5566']`.
     - **`TOL_BRIGHT` (up to 7 qualitative categories)**: `['#4477AA', '#EE6677', '#228833', '#CCBB44', '#66CCEE', '#AA3377', '#BBBBBB']`.
     - **`TOL_MUTED` (up to 9 qualitative categories)**: `['#CC6677', '#332288', '#DDCC77', '#117733', '#88CCEE', '#882255', '#44AA99', '#999933', '#AA4499']`.
8. **Reproducibility Discipline**:
   - Retain clean, reproducible plotting scripts alongside verified raw/cleaned datasets (e.g., UTF-8 / `utf-8-sig` CSVs and coordinate logs), run Python with `-B` (`--no-bytecode`) and write QA previews strictly to a temporary folder so `__pycache__` and scratch PNGs never pollute manuscript or vault directories.

---

## 2. Academic Labeling, Source Note Placement & Anti-Student-Memo Rules

- **Source Note Below Caption — NEVER Inside the Canvas**:
  Place concise provenance, denominator, and methodological notes (`资料来源：` / `出典：` / `Source:`) directly **under the figure caption** (`8–9 pt` / `小五号`) or in the slide footer — **NEVER** as an embedded `注：...` / `※注：...` / `Source:...` footer block inside the SVG or Matplotlib canvas.

| Forbidden Student-Memo / Internal Phrasing | Standard Academic Replacement |
|---|---|
| `（教科書再描画）` / `教材の概念` / `课本原图重绘` | State the substantive concept in the title (`柳田國男「方言周圏論」模式図`); credit the author in the source note (`出典：重永[1](図1-6, p.27)に基づき作図。`). |
| `※境界：...` / `防误用边界：` inside graphic | State analytical scope concisely in the caption note below the figure (`注：2013年調査であり、2026–2030年第三期協定の成果を検証するものではない。`). |
| `注：...` / `出典：...` / `Source:` stuffed inside SVG canvas | Move below the manuscript caption (or slide footer) so the figure canvas stays 100% clean. |
| `本レポート` / `本作业` inside a standalone graphic | Omit self-reference so the figure stands cleanly on its own. |
| Casual slash dates (`2/11`, `3/7`) mixed with full dates | Uniform academic date format (`2015-06-30` / `2016年6月` / `1966年4月`). |

---

## 3. Economics / Management / Social Science Serif Typography & Matplotlib Fallback

For Chinese / Bilingual Economics, Accounting, Management, and Social Science papers (`resources/econ-mgmt-serif-cjk.mplstyle`):

- **Default Font Pairing**:
  - **Chinese**: **`思源宋体`** (`Noto Serif SC` / `Source Han Serif SC`, fallback `SimSun`)
  - **English & Numerals**: **`Times New Roman`**
  - **Math Symbols**: **`STIX`** (`mathtext.fontset: stix`, `axes.unicode_minus: False`)
  - **Weights**: Regular (`normal`) for axes, tick labels, legends, and data labels; subtle bold reserved strictly for `(a)` / `(b)` panel headers.
- **Ban Slide-Deck Sans-Serif (`Microsoft YaHei`)**: Never use `Microsoft YaHei` or heavy PPT sans-serif fonts on scholarly serif figures.
- **Critical Matplotlib Multi-Font Fallback Rule**:
  In Matplotlib, setting `font.family: serif` alone causes `findfont` to stop at the first matching Latin font (`Times New Roman`) and render missing Chinese glyphs as **tofu boxes (`□`)**! Always list the ordered serif chain directly in `font.family` (as preconfigured in `resources/econ-mgmt-serif-cjk.mplstyle`):
  ```ini
  font.family: Times New Roman, Noto Serif SC, Source Han Serif SC, SimSun, Noto Serif JP, Yu Mincho, DejaVu Serif
  ```
  That enables per-glyph fallback: ASCII letters and numerals render in `Times New Roman`, while CJK glyphs fall back cleanly to `Noto Serif SC` (`思源宋体`) / `SimSun` across PNG, SVG, and PDF (`pdf.fonttype = 42`).

---

## 4. Japanese (`ja`) Orthography & Calque Hygiene (When Drafting Japanese Papers)

When a figure belongs to a Japanese academic manuscript:
1. **Zero Simplified Chinese or Non-Shinjitai Leaks**:
   - Audit EVERY kanji in every SVG and Matplotlib script. Common leaks: `效` (`U+6548`) → `効` (`U+52B9`) or `成果`; `县→県`, `图→図`, `产→産`, `质→質`, `济→済`, `进→進`, `选→選`, `迁→遷`, `农→農`, `护→護`, `补→補`, `偿→償`, `统→統`, `东→東`, `华→華`.
   - Note: `柳田國男` (historical proper name) and proper Chinese place/surname characters (`壩`, `漳`, `鄄`, `潞`, `歆`) are legitimate exceptions.
2. **Ban Chinese False Friends & Bureaucratic Calques**:
   - `成效` → **`成果`** / **`効果`** | `泥沙` → **`土砂`** | `戦略互動` → **`戦略的相互作用`**
   - `省会` / `遷都` → **`省都`** / **`省都移転`** | `外転` → **`域外移転`** / **`周辺移転`**
   - `連営` → **`共同経営`** | `流転` → **`振替`** / **`融通`** | `減雇` → **`雇用減`** / **`雇用の喪失`**
   - `生着率` → **`活着率`** | `基層自治体` → **`基礎自治体`** | `口径差` → **`乖離`** / **`対象範囲のずれ`**
   - `入度` / `反受` → **`入次数`** / **`逆方向の流入`** | `校正R²` → **`調整済みR²`** | `策定難産` → **`策定難航`** | `高差` → **`標高差`** / **`比高`**
3. **Consistent Source Footers & Citation Monotonicity**:
   - Keep author citation style identical across all figures and prose (e.g., `孫ら[5](p.971)` consistently rather than mixing `孫ほか` and `孫東琪ら`).
   - Verify that embedding a figure NEVER introduces `[k]` before `[k]` appears in prose.
   - Never link textbook figure numbers like `図1-6` or `図8-7` to manuscript figure `図1` (guard cross-reference regexes with negative lookahead `(?![\d\-–])`).
