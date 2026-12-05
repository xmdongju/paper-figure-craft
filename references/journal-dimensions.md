# Journal & Thesis Print Dimensions, Typography, and Table Specs

Always configure physical figure width **at creation time** so fonts render at true print point sizes without post-hoc scaling distortion.

---

## 1. Standard Print Width Presets

| Target Venue / Format | Single Column / Standard Width | Double Column / Full Text Width | Recommended Matplotlib `figsize` (inches) | Target Print Font Size |
|---|---|---|---|---|
| **Chinese / XMU A4 Thesis** (`210×297 mm`, L/T `25 mm`, R/B `20 mm`, text width `165 mm`) | `145–156 mm` (`5.7–6.14"`) centered | `156–162 mm` (`6.14–6.38"`) | Single plot: `(5.8, 3.2)`<br>2-panel: `(8.8, 3.0)` embedded at `156 mm` | Effective `7.5–9 pt` in print (`8–9.5 pt` at `8.8"` width) |
| **Japanese Geography Journals** (*Chirigaku Hyoron* / *Jinbun Chiri*) | `78–82 mm` (`3.1–3.2"`) | `165–170 mm` (`6.5–6.7"`) | Single: `(3.2, 2.4)`<br>Double: `(6.6, 2.8)` | `7–8.5 pt` sans-serif (`Yu Gothic` / `Meiryo` / `Arial`) |
| **Nature / Science** | `89 mm` (`3.50"`) | `183 mm` (`7.20"`) | Single: `(3.5, 2.4)`<br>Double: `(7.2, 3.0)` | Panel labels `8 pt` bold; body/ticks `7 pt` sans (`Arial` / `Helvetica`) |
| **IEEE Transactions** | `88.9 mm` (`3.50"`) | `181.9 mm` (`7.16"`) | Single: `(3.3, 2.5)`<br>Double: `(7.0, 2.8)` | `8 pt` serif (`Times New Roman`), 600 DPI raster fallback |

---

## 2. Vector Export & High-DPI Conversion Rules

1. **Primary Master Format**:
   - **LaTeX / journal portals**: Vector `.pdf` (with `pdf.fonttype = 42` so TrueType fonts embed cleanly — never Type-3 bitmap fonts!).
   - **Markdown / Obsidian / Web / Word pipeline**: Vector `.svg`.
2. **SVG Font Embedding Choice (`svg.fonttype`)**:
   - **`"path"` (Default for CJK & Cross-Platform Word/Browser Fidelity)**: Converts glyphs to crisp outlines so Japanese/Chinese text renders identically on Windows, macOS, Linux, WPS, and headless browsers with ZERO font-substitution overflow.
   - **`"none"` (Editable Text Mode)**: Use ONLY when the user explicitly plans to post-edit labels in Adobe Illustrator / Inkscape on a machine with the exact fonts installed.
3. **Converting Matplotlib SVGs to High-DPI PNG for Word (`.docx`)**:
   - **Critical `pt → px` conversion**: Matplotlib writes `<svg width="633.6pt" height="216pt">`. CSS/browsers render at `96 DPI`, whereas `pt` is `72 DPI`. Always compute viewport width as `int(round(pt_val * 96 / 72))` before screenshotting at `--force-device-scale-factor=3` (yielding `~2,500 px` wide ≈ **400+ DPI** at `156 mm` print width!).
   - Never upscale a low-res PNG; always re-render from vector SVG/PDF.

---

## 3. Manuscript Integration Norms (Captions, Tables, Cross-References)

- **Caption Placement (`表上・図下` / Table Above, Figure Below)**:
  - **Tables**: Bold centered caption **ABOVE** the table (`keep_with_next=True`), source note (`小五号 / 9 pt`) left-aligned **BELOW** the table.
  - **Figures**: Centered graphic (`keep_with_next=True`) + bold centered caption **BELOW** the graphic (`keep_with_next=True` if followed by source note) + left-aligned `9 pt` source note directly underneath.
- **Standard Three-Line Table (`三线表`, XMU / GB / Academic Standard)**:
  - Top rule of header row: **`1.0 pt`** (`sz="8"` in OOXML)
  - Bottom rule of header row: **`0.75 pt`** (`sz="6"`)
  - Bottom rule of table: **`1.0 pt`** (`sz="8"`)
  - Vertical borders & inner horizontal row lines: **`none`**
  - Repeat header row across page breaks (`w:tblHeader`) and prevent row splitting (`w:cantSplit`).
- **CJK + Latin Font Pairing (Zero Missing-Font Warnings)**:
  - **Japanese academic reports**: `Yu Mincho` (body) + `Yu Gothic` (headings) paired with `Times New Roman` / `Arial` for Latin/numbers (verify fonts are locally installed via `scripts/check_matplotlib_env.py`; scrub unused template fonts like `Courier`/`Cambria`/`Calibri` from `word/styles.xml`).
  - **Chinese academic theses**: `SimSun` (`宋体`) + `SimHei` (`黑体`) paired with `Times New Roman` / `Arial`.
- **Sequential Pinpoint Citations (`顺序编码制`)**:
  - Render `[n]` AND any immediately attached pinpoint page/figure/article locator (e.g., `[1](p.5)`, `[1](図8-7, p.263)`, `[26](第24条)`) **together in uniform superscript**, keeping `[n]` a live Word `REF _RefBibNN \h` cross-reference.
  - Never nest parentheses around panel references (`（図4（a））` → rewrite cleanly as `図4(a)の…`).
