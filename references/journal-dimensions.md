# Journal & Thesis Print Dimensions, Typography, and Export Specs

Always configure physical figure width **at creation time** so fonts render at true print point sizes without post-hoc scaling distortion.

---

## 1. Standard Print Width & Style Presets

| Target Venue / Format | Single Column / Standard Width | Double Column / Full Width | Recommended Matplotlib `figsize` (inches) | Target Print Font & Scale |
|---|---|---|---|---|
| **Economics / Accounting / Management / Social Science** (*JFE* / *JCF* / *经济研究* / *管理世界* / A4 Thesis) | `145–156 mm` (`5.7–6.14"`) centered | `156–165 mm` (`6.14–6.50"`) or `16:9` slide panel (`9.6–11.5"`) | Single: `(5.8, 3.2)`<br>2-panel: `(8.8, 3.2)`<br>16:9 slide chart: `(11.5, 4.95)` | **`Times New Roman` + `Noto Serif SC` (`思源宋体`) / `Source Han Serif SC` / `SimSun`**, `8.5–9.5 pt` regular weight (bold `(a)`/`(b)` headers only) |
| **Chinese / XMU A4 Thesis** (`210×297 mm`, text width `165 mm`) | `145–156 mm` (`5.7–6.14"`) centered | `156–162 mm` (`6.14–6.38"`) | Single plot: `(5.8, 3.2)`<br>2-panel: `(8.8, 3.0)` embedded at `156 mm` | `8.5–9.5 pt` serif (`econ-mgmt-serif-cjk.mplstyle`) or `7.5–9 pt` mono (`academic-mono-cjk.mplstyle`) |
| **Japanese Geography Journals** (*Chirigaku Hyoron* / *Jinbun Chiri*) | `78–82 mm` (`3.1–3.2"`) | `165–170 mm` (`6.5–6.7"`) | Single: `(3.2, 2.4)`<br>Double: `(6.6, 2.8)` | `7–8.5 pt` sans-serif (`Yu Gothic` / `Meiryo` / `Arial`) or `Yu Mincho` serif |
| **Nature / Science** (*Nature* Research Figure Guide) | `89 mm` (`3.50"`) | `183 mm` (`7.20"`) | Single: `(3.5, 2.45)`<br>Double: `(7.2, 3.0)` | Panel labels `8 pt` bold; body/ticks `7 pt` sans (`Arial` / `Helvetica`) |
| **IEEE Transactions** | `88.9 mm` (`3.50"`) | `181.9 mm` (`7.16"`) | Single: `(3.3, 2.5)`<br>Double: `(7.0, 2.8)` | `8 pt` serif (`Times New Roman`), 600 DPI raster fallback |

---

## 2. Vector + 600 DPI Export Triad (`SVG + PDF + PNG`)

For Track A scholarly delivery (especially Economics / Management / Accounting papers and slide/Word deliverables), export the complete triad:

1. **Master Vector `.svg`**:
   - Set `svg.fonttype = "path"` (default in all skill `.mplstyle` files) so `Times New Roman` + `Noto Serif SC` / `SimSun` / `Yu Mincho` glyphs render identically across Windows, macOS, Linux, Word, WPS, and browsers with zero font-substitution drift.
   - Switch to `svg.fonttype = "none"` ONLY when the user explicitly plans to post-edit labels in Adobe Illustrator / Inkscape on a machine with matching fonts installed.
2. **Publication Vector `.pdf`**:
   - Set `pdf.fonttype = 42` and `ps.fonttype = 42` so TrueType fonts embed cleanly for LaTeX and journal submission portals (never Type-3 bitmap fonts!).
3. **Default `600 DPI` `.png`**:
   - `resources/econ-mgmt-serif-cjk.mplstyle` sets `savefig.dpi: 600` (yielding ultra-sharp `600 DPI` print-ready PNGs directly from Matplotlib for Word `.docx` / PowerPoint `.pptx` embedding and pixel QA).
   - For pure Track B conceptual SVGs (without Matplotlib raster export), convert SVG → PNG at **`3x` CSS scale** via `scripts/render_and_audit_svg.py --scale 3` (`int(round(pt_val * 96 / 72))` when converting Matplotlib `pt` width/height to CSS px, yielding `400+ DPI` at print width). Never upscale a low-res PNG.

---

## 3. Manuscript Integration Norms (Captions, Tables, Cross-References)

- **Caption & Source Note Placement (`表上・図下` / Table Above, Figure Below)**:
  - **Tables**: Bold centered caption **ABOVE** the table (`keep_with_next=True`); `8–9 pt` (`小五号`) source note left-aligned **BELOW** the table.
  - **Figures**: Centered graphic (`keep_with_next=True`) + bold centered caption **BELOW** the graphic (`keep_with_next=True` if followed by source note) + left-aligned `8–9 pt` (`小五号`) source note (`资料来源：` / `出典：` / `Source:`) directly underneath. **Never** embed the `注：` / `Source:` footer inside the figure canvas itself.
- **Standard Three-Line Table (`三线表`, GB / XMU / Journal Standard)**:
  - Top rule of header row: **`1.0 pt`** (`sz="8"` in OOXML)
  - Bottom rule of header row: **`0.75 pt`** (`sz="6"`)
  - Bottom rule of table: **`1.0 pt`** (`sz="8"`)
  - Vertical borders & inner horizontal row lines: **`none`**
  - Repeat header row across page breaks (`w:tblHeader`) and prevent row splitting (`w:cantSplit`).
- **CJK + Latin Font Pairing (Zero Missing-Font Warnings)**:
  - **Chinese / Bilingual Economics, Management, Accounting & Social Science**: `思源宋体` (`Noto Serif SC` / `Source Han Serif SC`, fallback `SimSun`) + `Times New Roman` (`STIX` math). Ban `Microsoft YaHei` on scholarly serif figures.
  - **Chinese A4 General Thesis Body / Headings**: `SimSun` (`宋体`) + `SimHei` (`黑体`) + `Times New Roman`.
  - **Japanese Academic Reports**: `Yu Mincho` (body) + `Yu Gothic` (headings) paired with `Times New Roman` / `Arial` for Latin/numbers (verify fonts via `scripts/check_matplotlib_env.py`; scrub unused template fonts like `Courier`/`Cambria`/`Calibri` from `word/styles.xml`).
- **Sequential Pinpoint Citations (`顺序编码制`)**:
  - Render `[n]` AND any immediately attached pinpoint page/figure/article locator (e.g., `[1](p.5)`, `[1](図8-7, p.263)`) together in uniform superscript, keeping `[n]` a live Word `REF` cross-reference.
  - Never nest parentheses around panel references (`（図4（a））` → `図4(a)` / `图1(a)`).
