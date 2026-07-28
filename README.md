# paper-trail

读论文的 agent skill：从本地 PDF 重建论证链，生成**可核查、可归档、可积累**的中文阅读笔记，并把每篇论文织入你的个人学术脉络。

适用于 SKILL.md 生态的 agent 环境（Kimi Code、Claude Code 等）。面向物理、化学、生物方向的深度阅读，尤其针对酶催化、定向进化、磁场/光生物调控、自旋化学与量子生物学做了领域定制。

## 为什么是它不是"再总结一段摘要"

- **每条论断都能回查**：关键论断强制带证据锚点（`[PDF p. 6, Fig. 2B]`、`[PDF p. 7, Eq. 3]`），无法定位的论断不得写入笔记。写入前还有一轮自检，逐条核对数字、锚点和标注。
- **论文说的和 AI 想的严格分离**：全文区分"论文报告 / 分析推断 / 无法判断"三类表述；强机制主张（如"量子""磁感应"）采用更高证据门槛。
- **关键图表必须看图**：不只依赖文本提取，页面渲染后逐图核对；扫描件走 OCR；公式以页面图像为准逐符号核对。
- **四种阅读模式**：速读 / 精读 / 结论对比 / 方法对比，模板按需加载，速读追问可升级为精读笔记。
- **领域透镜**：`references/personal-research-lens.md` 按模块挂载专项检查——酶催化四问（体系是什么 / 数据可不可信 / 结论能外推多远 / 是不是真亮点，含概念亮点检验）、定向进化、磁场光调控、自旋化学。
- **学术脉络**：后向链默认离线执行——从引用语境提炼 2–5 篇学术前驱，每环一句话 delta（前人做到什么 / 留下什么问题 / 本文改了哪一环）；前向链默认关闭，按需用白名单数据源（OpenAlex、Crossref 等 12 个，含限速）查被引，区分"传承"与"引用"、质疑类工作单列。每篇论文同步织入按主题积累的 `脉络-<主题>.md` 地图。
- **归档工程化**：每篇论文的 PDF + 笔记 MD + 渲染 HTML 归入同名文件夹；文件名体现角色；不静默覆盖；HTML 自包含（KaTeX + 一键复制归档卡片按钮）。
- **离线优先**：论文内容只来自本地 PDF，不联网下载文献；联网仅限白名单数据源、默认关闭、按比例使用，引用必须来自本轮真实检索并附链接。

## 目录结构

```text
paper-trail/
├── SKILL.md                       # 主提示词
├── agents/openai.yaml             # agent 界面元数据
├── references/
│   ├── personal-research-lens.md  # 领域模块（个人研究透镜）
│   ├── quick-note-template.md     # 速读模板
│   ├── deep-note-template.md      # 精读模板
│   ├── comparison-note-template.md# 对比模板
│   └── web-sources.md             # 联网数据源白名单
└── scripts/render-note.py         # MD → 自包含 HTML
```

## 安装

把整个 `paper-trail/` 目录复制到 agent 的 skills 目录即可：

- Kimi Code：`~/.kimi-code/skills/`
- Claude Code：`~/.claude/skills/`
- 其他：`~/.agents/skills/`

## 使用

把论文 PDF 放在本地任意目录，然后对 agent 说：

- "这篇文章讲了什么" → 速读笔记
- "带我读懂这篇文章" → 精读笔记
- "这两篇为什么结论不一样" → 对比笔记
- "查一下这篇的脉络" → 联网执行前向链

笔记默认写到 PDF 同级的 `第一作者-年份-短标题/` 文件夹；需要阅读版时让 agent 渲染 HTML。

## 依赖

- 必需：`pdftotext`（poppler）
- 可选（页面渲染 / 扫描件 / 公式核对）：Python + `pymupdf`
- 可选（HTML 渲染）：Python + `markdown` + `pymdown-extensions`
- 建议在项目内建虚拟环境：`python -m venv .venv && pip install pymupdf markdown pymdown-extensions`

## 致谢

设计过程中评估并借鉴了 [RealZYZhang/paper-reader-heilmeier](https://github.com/RealZYZhang/paper-reader-heilmeier) 的归因纪律与引用纪律，在此致谢。

## License

MIT（见 [LICENSE](LICENSE)）。
