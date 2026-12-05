# Paper Figure Craft

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](scripts/render_and_audit_svg.py)

> 一个专注**「去 AI 味、出版级学术图表」**的 Agent Skill（与 [`paper-final-auditor`](https://github.com/xmdongju/paper-final-auditor) 配套使用）。固化经济/会计/管理/社科实证论文默认绘图规范（`思源宋体` + `Times New Roman` + 纯白 `#FFFFFF` + `K-Dense-AI` `OKABE_ITO_ON_WHITE` 色盲安全配色 + `SVG + PDF + 600 DPI PNG` 三件套），结合科研可视化工程规范与真实中日英论文绘图踩坑经验，让 AI 产出的论文配图真正像人类学者用 **Matplotlib / R + Illustrator / TikZ** 绘制的期刊图，而不是灰底/粉彩卡片或圆角方框堆砌的 PPT 信息图。
>
> **English**: An agent skill for crafting publication-grade, de-AIed academic figures (`SVG + PDF + 600 DPI PNG` + `3x` SVG visual QA) across Chinese, Japanese, and English scholarly papers. Codifies the Economics / Accounting / Management / Social Science serif default (`Times New Roman` + `Noto Serif SC` / `Source Han Serif SC` / `SimSun`), dual-track rendering, anti-AI-smell rules, honest data encoding, CJK academic orthography, and automated preflight auditing.

---

## 为什么需要它（解决哪些「AI 绘图痛点」）

普通 AI 画论文配图时，即使要求“极简学术风”，依然会反复掉进以下典型陷阱：

1. **PPT 粉彩卡片、彩色顶条与圆角卡片病（Slide-Deck & Pastel-Card Smell）**：在经管/社科学术论文里误用粗黑 `Microsoft YaHei`（微软雅黑），或在概念/流程图中塞满浅蓝/浅绿/浅粉等**粉彩底色卡片 + 粗彩色顶条**与 `rx >= 3` 对称圆角框；应改用 **`Times New Roman` + `思源宋体`（常规字重，仅 `(a)`/`(b)` 面板标题微加粗）**，概念/流程图严守 **纯 `#FFFFFF` TikZ/岩波线稿风格（`rx="0"`–`"1"`、`#000000` 细边框、零粉彩底、零彩色顶条）**；
2. **图内夹带注释与冗余双标**：把本应放在图题下方的 `注：...` / `出典：...` / `Source:` 塞进画布内部，或同时保留**图例框 + 完整系列名直接标注**造成双倍重复；
3. **信息图卡片病与海报套壳病**：在统计图下面塞灰底要点框（`#FAFAFA` + `・` 列表、`空間帰結：`、`結論：`、`※注：`），或整篇论文多张图全套同一宽幅双栏黑白大框模板；
4. **滥用大粗柱状图与手写假 SVG**：2–9 组跨经济体/指标比较也硬画巨型粗柱状图，甚至用手工 SVG 拼出不等距时间轴或错误分母轴；实证回归应优先使用**系数点估与置信区间图（dot-and-CI）**，少量类别比较优先使用 **Cleveland 点图 / 细棒棒糖图**，且所有定量图强制走 Matplotlib/R；
5. **东亚多语学术正字、口径与盲交问题**：日文图混入简体汉字或直译假朋友（`效→効`、`成效→成果`、`外転/連営/流転`），时间窗口/对比基准不统一、缺失单位/分母/不确定性说明，或未看高清渲染像素直接交付导致豆腐块（`□`）、文字截断、箭头被遮罩切头。

---

## 经管 / 社科默认科研绘图规范 + 双轨路由

- **默认样式预设（[`econ-mgmt-serif-cjk.mplstyle`](resources/econ-mgmt-serif-cjk.mplstyle)）**：
  - 纯白 `#FFFFFF` 背景；中文 **`思源宋体`**（`Noto Serif SC` / `Source Han Serif SC`，回退 `SimSun`），英文/数字 **`Times New Roman`**，公式 **`STIX`**（`axes.unicode_minus: False`）；
  - 常规字重（仅 `(a)`/`(b)` 面板标题微加粗），`8.5–9.5 pt` 印刷字号，内向刻度（`in`），`0.65 pt` `#000000` L 形单侧坐标轴（去顶右框线），默认关闭网格（`axes.grid: False`，仅点图等按需加 `#D9D9D9`, `0.45 pt`, `--` 水平导引线），严格采用上游 `K-Dense-AI` **`OKABE_ITO_ON_WHITE`** 色盲安全循环（`#0072B2`, `#D55E00`, `#009E73`, `#CC79A7`, `#000000`）+ 线型循环（未高亮对照组使用纯灰阶 `#555555` / `#888888` / `#D9D9D9` / `#EFEFEF` 或空心 `#FFFFFF`）；
  - 统一输出 **`SVG + PDF + 600 DPI PNG`**（`savefig.dpi: 600`、`svg.fonttype: path`、`pdf.fonttype: 42`），并保留可复现脚本与清洗后原始数据，图注与 `资料来源：` 置于图题下方 `8–9 pt`（绝不塞入画布内部）。
- **Track A（定量数据图）**：回归系数点估与 CI 图、Cleveland 点图、事件研究/时间序列、发散边际效应图、散点/柱状图 → **强制使用 `matplotlib` 导出**（默认 `econ-mgmt-serif-cjk.mplstyle`；纯黑白日文地理/激光打印用 [`academic-mono-cjk.mplstyle`](resources/academic-mono-cjk.mplstyle)；CNS 彩刊用 [`nature-clean.mplstyle`](resources/nature-clean.mplstyle)）。
- **Track B（概念机理 / 制度流程线稿）**：治理控制闸门、制度泳道、四象限矩阵、递进时间轴 → **纯 `#FFFFFF` TikZ / 岩波线稿 SVG**（`rx="0"`–`"1"`，起手模板见 [`svg-schematic-starter.svg`](resources/svg-schematic-starter.svg)），文字减量 70%+，零粉彩底卡片、零粗彩色顶条、零圆角卡片群、零图内注释脚栏。
- **四阶闭环验证**：数据/口径与可复现核验 → 静态脚本反 AI 味与正字法预检（`scripts/render_and_audit_svg.py`） → `600 DPI` / `3x` 高清 PNG 渲染 → 逐图像素级视觉验收与复修。

---

## 目录结构

```text
paper-figure-craft/
├── SKILL.md                          # 核心指令、经管/社科默认规范、双轨路由与去 AI 味铁律
├── README.md                         # 项目说明与安装用法
├── LICENSE                           # MIT 开源协议
├── references/
│   ├── anti-ai-aesthetics.md         # 12 条去 AI 味反模式对照（Before / After）
│   ├── honest-encoding-and-cjk.md    # 诚实编码、Matplotlib Serif 回退与中日英正字法
│   ├── journal-dimensions.md         # 经管期刊/A4论文/Nature/IEEE 尺寸与 600 DPI 导出规范
│   └── qa-checklist.md               # 4 轮闭环 QA 验收清单
├── resources/
│   ├── econ-mgmt-serif-cjk.mplstyle  # 经管/会计/管理/社科默认衬线样式（Times + 思源宋体, 600 DPI）
│   ├── academic-mono-cjk.mplstyle    # 中日英黑白激光打印无衬线科研样式表
│   ├── nature-clean.mplstyle         # 彩印/CNS 克制科研样式表（Okabe-Ito 色盲安全）
│   └── svg-schematic-starter.svg     # 高留白直角建筑线稿 SVG 起手模板
└── scripts/
    ├── check_matplotlib_env.py       # 本机 matplotlib、Noto Serif SC/SimSun/Times 与渲染器自检
    └── render_and_audit_svg.py       # 零依赖 SVG 去 AI 味/圆角卡片/内嵌图注预检 + 3x PNG 渲染器
```

---

## 安装与使用

### 作为 Agent Skill 安装（Antigravity / Codex / Claude Code）

克隆至本地全局或项目级 `.agents/skills/`（或 `.claude/skills/`）目录即可自动发现：

```bash
git clone https://github.com/xmdongju/paper-figure-craft.git ~/.agents/skills/paper-figure-craft
```

### 运行内置脚本

```bash
# 1. 检测本机 matplotlib、思源宋体/Times New Roman 与 SVG 渲染器实装情况
python -B scripts/check_matplotlib_env.py

# 2. 对目录下全部 SVG 执行去 AI 味/正字法静态审计 + 3x 高清 PNG 渲染
python -B scripts/render_and_audit_svg.py path/to/assets/ --lang zh --out-dir ./qa_pngs --scale 3
```

---

## 致谢与参考规范

本 Skill 在真实多语种期刊与学位论文实战经验之上，系统吸收并致敬了以下开源项目与出版指南的优秀规范：

- **`K-Dense-AI/scientific-agent-skills`**（`scientific-visualization`）：诚实编码护栏、缺失值与不确定性披露、色盲/灰度冗余编码与交付核验；
- **`garrettj403/SciencePlots`**（`SciencePlots`）：期刊级 `.mplstyle` 预设体系（`science`、`ieee`、`nature`、`cjk-sc`、`cjk-jp`）及印刷样式循环；
- **`rougier/scientific-visualization-book`**（Nicolas P. Rougier）：印刷物理尺寸锁定、字体与 `zorder` 白底遮罩、直接数据标注与克制留白美学；
- **`jiutongzhao/scientific-plotting-conventions`**：科研绘图比例、尺度与结构一致性公约；
- **`jing1312/nature-figure-skill`**、**`Atilaac/journalfig`**、**`MICS-Lab/figure_tips`**、**`TingxiYu/academic-figure-skill`**：期刊插图排版尺度、面板组织、图型分诊与多轮闭环 QA 流程；
- **Nature Research Figure Guide** 与 **Claus O. Wilke (*Fundamentals of Data Visualization*, `clauswilke/dataviz`)**：出版级矢量/DPI 制图标准、比例墨水原则与线性坐标规范。

## License

[MIT](LICENSE)
