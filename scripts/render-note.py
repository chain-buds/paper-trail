"""将 paper-trail 的 Markdown 笔记渲染为自包含 HTML（内联样式、目录、KaTeX 公式、代码块复制按钮）。

用法：python render-note.py <笔记.md>
输出：同目录同名 .html。HTML 只由本脚本从 MD 生成，不手改；MD 修改后重新运行本脚本。
公式渲染依赖 KaTeX CDN，离线打开时公式显示为源码，其余内容不受影响。
"""

import sys
from pathlib import Path

import markdown

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {{delimiters: [{{left: '$$', right: '$$', display: true}}, {{left: '\\\\(', right: '\\\\)', display: false}}]}});"></script>
<style>
  body {{ max-width: 880px; margin: 2rem auto; padding: 0 1.2rem; color: #1f2328;
         font-family: "Segoe UI", "Microsoft YaHei", "PingFang SC", sans-serif; line-height: 1.75; }}
  h1 {{ font-size: 1.6rem; border-bottom: 2px solid #d0d7de; padding-bottom: .4rem; }}
  h2 {{ font-size: 1.25rem; margin-top: 2rem; border-bottom: 1px solid #eaecef; padding-bottom: .25rem; }}
  h3 {{ font-size: 1.05rem; margin-top: 1.4rem; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: .92rem; }}
  th, td {{ border: 1px solid #d0d7de; padding: .4rem .6rem; text-align: left; vertical-align: top; }}
  th {{ background: #f6f8fa; }}
  tr:nth-child(even) td {{ background: #fafbfc; }}
  code {{ background: #eff1f3; border-radius: 4px; padding: .1em .35em; font-size: .88em; }}
  pre {{ position: relative; }}
  pre code {{ display: block; padding: .8rem 1rem; overflow-x: auto; line-height: 1.5; white-space: pre-wrap; word-break: break-word; }}
  .copy-btn {{ position: absolute; top: .4rem; right: .4rem; padding: .15rem .55rem; font-size: .75rem;
              border: 1px solid #d0d7de; border-radius: 6px; background: #f6f8fa; color: #57606a; cursor: pointer; }}
  .copy-btn:hover {{ background: #eaeef2; color: #1f2328; }}
  blockquote {{ margin: 1rem 0; padding: .2rem 1rem; border-left: 4px solid #d0d7de; color: #57606a; }}
  a {{ color: #0969da; text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  @media print {{ body {{ margin: 0; max-width: none; }} .copy-btn {{ display: none; }} }}
</style>
</head>
<body>
{content}
<script>
document.addEventListener('DOMContentLoaded', () => {{
  document.querySelectorAll('pre').forEach(pre => {{
    const btn = document.createElement('button');
    btn.className = 'copy-btn';
    btn.textContent = '复制';
    btn.addEventListener('click', async () => {{
      const code = pre.querySelector('code');
      const text = (code ? code.innerText : pre.innerText);
      try {{
        await navigator.clipboard.writeText(text);
        btn.textContent = '已复制';
      }} catch (e) {{
        btn.textContent = '复制失败';
      }}
      setTimeout(() => {{ btn.textContent = '复制'; }}, 1500);
    }});
    pre.appendChild(btn);
  }});
}});
</script>
</body>
</html>
"""


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("用法：python render-note.py <笔记.md>")
    md_path = Path(sys.argv[1])
    if not md_path.is_file():
        sys.exit(f"找不到文件：{md_path}")
    content = markdown.markdown(
        md_path.read_text(encoding="utf-8"),
        extensions=["tables", "fenced_code", "toc", "pymdownx.arithmatex"],
        extension_configs={"pymdownx.arithmatex": {"generic": True}},
    )
    out = md_path.with_suffix(".html")
    out.write_text(HTML_TEMPLATE.format(title=md_path.stem, content=content), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
