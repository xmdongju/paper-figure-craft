# Honest Data Encoding & CJK Academic Orthography

Synthesized from Claus Wilke's *Fundamentals of Data Visualization*, `K-Dense-AI/claude-scientific-skills`, Japanese geography journal norms (*Chirigaku Hyoron* / *Jinbun Chiri*), and Chinese university thesis rules (GB/T 7714 / XMU `厦大教〔2016〕5号`).

---

## 1. Honest Encoding Guardrails (Data Integrity Before Aesthetics)

1. **Proportional Ink (Zero Baseline)**: All bar charts and filled area charts MUST start at `0`. Only dot plots, line charts, or slope graphs may use a nonzero baseline (and should clearly note context or breaks).
2. **Strictly Linear Quantitative & Time Axes**:
   - On any time-series line chart, X coordinates MUST be linear in real time (e.g., `2010, 2015, 2018, 2020, 2023` must have gaps proportional to `5 : 3 : 2 : 3`). Placing irregular survey years at equal horizontal intervals distorts slopes by 2×+ and is a P0 visualization error.
3. **Never Mix Denominators Silently**:
   - If Panel (a) shows 3 bars measured as "% of provincial total" and a 4th bar measured as "% of river basin area", separate them with a horizontal dashed divider and explicit axis/item labels (`（全省比）` vs `（流域比）`).
4. **Numerator / Denominator Fidelity**:
   - Double-check percentages against the primary source word-for-word (e.g., "relocating manufacturing firms accounted for 36% of **all** firms" ≠ "surrounding areas absorbed 36% of relocating firms").
5. **No Fabricated Precision or Unit Errors**:
   - Never add `.0` to integers reported as whole numbers in the source (`+14`, `-15`, `-18`, not `+14.0`, `-15.0`, `-18.0`).
   - Distinguish **relative `%`** from **percentage points (`%ポイント` / `%pt` / 个百分点)** when plotting probability marginal effects or survival-rate threshold shifts.
6. **Temporal & Causal Scope Honesty**:
   - Never use an older survey (e.g., a 2013 household choice experiment) to visually imply evaluation of a later policy round (e.g., 2026–2030). State the survey year in the panel title and note the scope boundary explicitly in the caption note.
7. **Redundant Accessibility Encoding**:
   - Never rely solely on hue. Pair grayscale luminance / color with line style (`-`, `--`, `:`, `-.`), marker shape (`o`, `s`, `^`, `D`), hollow vs. filled faces, or direct text labels so every figure remains 100% legible in B&W laser printing and deuteranopia/protanopia vision.

---

## 2. Academic Labeling & Anti-Student-Memo Rules

| Forbidden Student-Memo Phrasing | Standard Academic Replacement |
|---|---|
| `（教科書再描画）` / `教材の概念` / `课本原图重绘` | State the substantive concept in the title (`柳田國男「方言周圏論」模式図`); credit the author in the source note (`出典：重永[1](図1-6, p.27)に基づき作図。`). |
| `※境界：...` / `防误用边界：` (leaked research-note jargon) | `※注：2013年調査であり、2026–2030年第三期協定の成果を検証するものではない。` |
| `本レポート` / `本作业` inside a standalone graphic | Omit self-reference so the figure stands cleanly on its own. |
| Casual slash dates (`2/11`, `3/7`) mixed with full dates (`1966年4月24日`) | Uniform academic date format (`1958年3月` / `1966年4月` / `1973年7月`). |

---

## 3. Japanese (`ja`) Orthography & Calque Hygiene (When Drafting Japanese Papers)

When a figure belongs to a Japanese academic manuscript:
1. **Zero Simplified Chinese or Non-Shinjitai Leaks**:
   - Audit EVERY kanji in every SVG and Matplotlib script. Common leaks: `效` (`U+6548`) → `効` (`U+52B9`) or `成果`; `县→県`, `区` (same), `图→図`, `产→産`, `质→質`, `济→済`, `进→進`, `选→選`, `迁→遷`, `农→農`, `护→護`, `补→補`, `偿→償`, `统→統`, `国→国`, `东→東`, `华→華`.
   - Note: `柳田國男` (historical proper name) and proper Chinese place/surname characters (`壩`, `漳`, `鄄`, `潞`, `歆`) are legitimate exceptions.
2. **Ban Chinese False Friends & Bureaucratic Calques**:
   - `成效` → **`成果`** / **`効果`**
   - `泥沙` → **`土砂`**
   - `戦略互動` → **`戦略的相互作用`**
   - `省会` / `遷都` (for provincial capital) → **`省都`** / **`省都移転`**
   - `外転` (anatomical abduction in Japanese!) → **`域外移転`** / **`周辺移転`**
   - `連営` (military camps in Japanese!) → **`共同経営`**
   - `流転` (Buddhist transmigration in Japanese!) → **`振替`** / **`融通`**
   - `減雇` (invented compound!) → **`雇用減`** / **`雇用の喪失`**
   - `生着率` (medical transplant term) → **`活着率`** (forestry/afforestation)
   - `基層自治体` (for Japanese municipalities) → **`基礎自治体`**
   - `口径差` → **`乖離`** / **`対象範囲のずれ`**
   - `入度` / `反受` → **`入次数`** / **`逆方向の流入`**
   - `校正R²` → **`調整済みR²`**
   - `策定難産` → **`策定難航`**
   - `高差` → **`標高差`** / **`比高`**
3. **Consistent Source Footers & Citation Monotonicity**:
   - Keep author citation style identical across all figures and prose (e.g., `孫ら[5](p.971)` consistently rather than mixing `孫ほか` and `孫東琪ら`).
   - Verify that embedding a figure NEVER introduces `[k]` before `[k]` appears in prose (place complex summary figures AFTER the paragraph that introduces their cited sources).
   - Never link textbook figure numbers like `図1-6` or `図8-7` to manuscript figure `図1` (guard cross-reference regexes with negative lookahead `(?![\d\-–])`).
