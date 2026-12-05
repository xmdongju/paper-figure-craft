# Paper Figure Craft

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](scripts/render_and_audit_svg.py)

> 一个专注**「去 AI 味、出版级学术图表」**的 Agent Skill（与 [`paper-final-auditor`](https://github.com/xmdongju/paper-final-auditor) 配套使用）。融合高星科研可视化项目工程规范与真实中日英论文绘图踩坑经验，让 AI 产出的论文配图真正像人类学者用 **Matplotlib / R + Illustrator** 绘制的期刊图，而不是灰底卡片堆砌的 PPT 信息图。
>
> **English**: An agent skill for crafting publication-grade, de-AIed academic figures (vector SVG/PDF + 3x visual QA) across Japanese, Chinese, and English papers. Combines dual-track rendering (Matplotlib for quantitative data vs. minimal line-art SVG for conceptual/textbook diagrams), honest data encoding, CJK academic orthography, and automated preflight auditing.

---

## 为什么需要它（解决哪些「AI 绘图痛点」）

普通 AI 画论文配图时，即使要求“黑白极简风”，依然会反复掉进以下 5 个典型陷阱：

1. **信息图卡片病（Infographic Smell）**：在柱状图/折线图下面塞一大块灰底要点框（`#FAFAFA` + `・` 列表、`空間帰結：`、`結論：`、`※注：`），本质上是把正文塞进 PPT 卡片；
2. **海报套壳病**：整篇论文 5–7 张图全套同一个「880px 顶底双黑线＋左右双栏(a)(b)」模板，毫无真实期刊按内容自然构图的呼吸感；
3. **手写 SVG 假统计图**：用手工 SVG 拼接柱状图或时间轴，导致不等年份跨度被等距排布（斜率扭曲 2 倍以上）、刻度不精确、数值标签压穿参考虚线；
4. **东亚多语学术正字与体例失范**：日文图里混入简体/非新字体（如 `效→効`、`成效→成果`）、把参考书标成「教科書/教材/再描画」、中文直译假朋友（`外転/連営/流転/減雇`）、表题放在表下违背「表上・图下」、图内超前引文破坏顺序编码单调性；
5. **盲交不看渲染像素**：直接交付未经高清渲染核验的 SVG，导致打开 Word/WPS 后文字截断、箭头被遮罩切头、相邻时间节点标签撞车、虚线透底穿字。

---

## 核心架构：双轨路由 + 四阶闭环 QA

- **Track A（定量数据图）**：柱状图、折线/时间序列、发散边际效应图、散点/箱线图、真实时间轴 → **强制使用 `matplotlib` 导出科研矢量 SVG/PDF**，加载 [`academic-mono-cjk.mplstyle`](resources/academic-mono-cjk.mplstyle) 或 [`nature-clean.mplstyle`](resources/nature-clean.mplstyle)（真线性轴、含零基线、去顶右框线、白底 `bbox` 防穿线）。
- **Track B（概念机理 / 教材重绘图）**：四象限矩阵、空间断面、制度博弈、方言周圈论/扩散模式图 → **高留白纯线稿 SVG**（文字减量 70%+，出典按规范移至图下方小五号注栏，零灰底总结框）。
- **四阶闭环验证**：数据诚实校验 → 静态脚本反 AI 味与正字法预检（`scripts/render_and_audit_svg.py`） → `3x` 高清 PNG 批量渲染（自动换算 `matplotlib` `pt→px`） → 逐图像素级视觉验收与复修。

---

## 目录结构

```text
paper-figure-craft/
├── SKILL.md                          # 核心指令、双轨路由与 7 条去 AI 味铁律
├── README.md                         # 项目说明与安装用法
├── LICENSE                           # MIT 开源协议
├── references/
│   ├── anti-ai-aesthetics.md         # 去 AI 味反模式对照（Before / After）
│   ├── honest-encoding-and-cjk.md    # 诚实编码铁律 + 中日英学术正字法与避坑词表
│   ├── journal-dimensions.md         # Nature / IEEE / 国内A4论文 / 日本地理期刊尺寸表
│   └── qa-checklist.md               # 4 轮闭环 QA 验收清单
├── resources/
│   ├── academic-mono-cjk.mplstyle    # 中日英黑白激光打印科研样式表
│   ├── nature-clean.mplstyle         # 彩印/CNS 克制科研样式表（Okabe-Ito 色盲安全）
│   └── svg-schematic-starter.svg     # 高留白教材/机理线稿 SVG 起手模板
└── scripts/
    ├── check_matplotlib_env.py       # 本机 matplotlib 与 CJK 字体实装自检
    └── render_and_audit_svg.py       # 零依赖 SVG 去 AI 味/正字法预检 + 3x PNG 批量渲染器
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
# 1. 检测本机 matplotlib 与中日文字体实装情况
python -B scripts/check_matplotlib_env.py

# 2. 对目录下全部 SVG 执行去 AI 味/正字法静态审计 + 3x 高清 PNG 渲染
python -B scripts/render_and_audit_svg.py path/to/assets/ --lang ja --out-dir ./qa_pngs --scale 3
```

---

## 致谢与借鉴的高星开源项目

本 Skill 在真实多语种论文实战经验之上，系统吸收并致敬了以下 GitHub 高星开源项目的优秀工程理念：

- [**K-Dense-AI/claude-scientific-skills**](https://github.com/K-Dense-AI/claude-scientific-skills)（`skills/scientific-visualization`）：诚实编码护栏、缺失值与不确定性披露、色盲/灰度冗余编码、交付成品核验原则；
- [**rougier/scientific-visualization-book**](https://github.com/rougier/scientific-visualization-book)（Nicolas P. Rougier）：印刷物理尺寸锁定、`zorder` 与白底遮罩、直接数据标注与克制留白美学；
- [**garrettj403/SciencePlots**](https://github.com/garrettj403/SciencePlots)：期刊级 `.mplstyle` 预设体系（`science`、`ieee`、`nature`、`cjk-jp`、`cjk-sc`）及黑白印刷 `color + linestyle` 循环设计；
- [**clauswilke/dataviz**](https://github.com/clauswilke/dataviz)（Claus O. Wilke）：*Fundamentals of Data Visualization* 比例墨水原则、线性时间轴规范与「Ugly / Bad / Wrong」反模式框架；
- [**TingxiYu/academic-figure-skill**](https://github.com/TingxiYu/academic-figure-skill)：意图分诊、图型分类、样式基线注入与多轮闭环 QA 工作流。

## License

[MIT](LICENSE)
