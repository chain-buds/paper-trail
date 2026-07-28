# AGENTS.md — paper-trail 项目上下文

写给后续维护本项目的 agent：读完这个文件再动手。

## 这是什么

`paper-trail`（原名 read-paper，2026-07-28 更名）是一个读论文的 agent skill（SKILL.md 生态，Kimi Code / Claude Code 通用）。从本地 PDF 重建论文论证链，生成中文结构化笔记，核心原则是：**证据锚定、三类表述分离、领域透镜、学术脉络积累、离线优先**。

- 仓库：`D:/4.Projects/skills-dev/paper-trail`（独立 git 仓库，公开：https://github.com/chain-buds/paper-trail，MIT）
- 安装副本：`C:/Users/l/.kimi-code/skills/paper-trail/`。**改了 SKILL.md / references / agents / scripts 后必须同步过去**（直接 cp 覆盖）。

## 关键设计决策（改代码时不得违反，除非用户明说）

1. **证据锚定是硬规则**：关键论断必须带 `[PDF p. X, Fig./Table/Eq./§]` 锚点，无法定位不写入；写入前过"写入前自检"五项。
2. **三类表述**：论文报告 / 分析推断（须标注）/ 无法判断。强机制主张（量子、磁感应）用更高证据门槛。
3. **离线优先**：论文内容只来自本地 PDF，禁止联网下载文献；联网默认关闭，仅用户明确要求、前向链、补充例证时开启；可用数据源仅限 `references/web-sources.md` 白名单并遵守限速；网络信息必须本轮实查并附链接。
4. **学术脉络**：后向链默认离线执行（引用语境 2–5 环，一句话 delta，标作者自述/推断）；前向链默认关闭；不读链上节点（需要时列清单请用户提供 PDF）；脉络地图按主题维护 `脉络-<主题>.md`。
5. **归档约定**：每篇论文一个 `第一作者-年份-短标题/` 文件夹（PDF+MD+HTML 同组）；对比笔记放独立 `A-vs-B-对比/` 文件夹；不静默覆盖已有笔记。
6. **MD 为主，HTML 为渲染产物**：HTML 只由 `scripts/render-note.py` 从 MD 生成，**永不手改 HTML**；MD 改了重新渲染。
7. **PDF 不入 git**：`.gitignore` 已排除 `*.pdf`（版权+体积；历史上清过一次，Burd 那篇是非 OA 的 Nature）。提交前注意 `git status` 别把 PDF 加进去。

## 开发环境

- Python 环境：`D:/4.Projects/skills-dev/.venv`（pymupdf、markdown、pymdown-extensions、git-filter-repo）。不在仓库内，不要提交。
- `pdftotext` 可用但输出可能是 Latin-1，需 `iconv` 转 UTF-8 再读；PyMuPDF 是 Windows 原生程序，路径用 Windows 形式（不认 Git Bash 的 `/tmp`）。
- 提交信息用中文；推送 `git push`（origin = GitHub，凭据已配）。

## 仓库内的外围文档（不追踪）

`paper-trail-项目进展.md/.html`、`paper-trail-博客草稿.md` 放在仓库目录但已被 .gitignore 排除——进展总结和博客草稿，改了不用提交；HTML 用 render-note.py 重新渲染。

## 当前状态与待办（2026-07-28）

- 四模式全部实战过：Burd-2026（速读+精读）、Abrahams-2026（速读+精读）、两篇方法对比（独立文件夹）；仓库内这两个论文文件夹和脉络地图是刻意保留的公开示例。
- 待办：物理/化学/合成生物学领域模块（用户主导内容，别自己编）；Semantic Scholar 接入（等用户 API key 并确认）；ego-lite 浏览后端（暂缓）；脉络地图可视化（暂缓）；精读笔记轻重分级；自检升级为脚本级原文命中验证（参照 c-narcissus/agent-paper-grounded-reading）。
- 详细历史见 `paper-trail-项目进展.md`。
