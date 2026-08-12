#!/usr/bin/env python3
"""Convert probability markdown notes to HTML with MathJax-rendered math."""

import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
MODULES_DIR = ROOT / "modules"

PAGE_TITLE = "Probability Curriculum and Topic Checklist"

BLOCK_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.DOTALL)
INLINE_MATH_RE = re.compile(r"\$([^$\n]+?)\$")

CSS = """
:root {
  --bg: #0f1115;
  --panel: #171a21;
  --panel-2: #1d212b;
  --border: #2a2f3a;
  --text: #e6e9ef;
  --muted: #9aa4b2;
  --accent: #4f8cff;
  --accent-soft: rgba(79, 140, 255, 0.12);
  --green: #3fb950;
  --mono: "JetBrains Mono", "Fira Code", ui-monospace, monospace;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font: 17px/1.7 -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
}
.wrap { max-width: 860px; margin: 0 auto; padding: 32px 24px 96px; }
nav.topnav {
  display: flex; gap: 8px; align-items: center; flex-wrap: wrap;
  background: var(--panel); border: 1px solid var(--border);
  border-radius: 12px; padding: 10px 16px; margin: 24px auto;
  position: sticky; top: 12px; z-index: 50;
}
nav.topnav .crumb { color: var(--muted); font-size: 14px; }
nav.topnav a {
  color: var(--accent); text-decoration: none; font-size: 14px;
  padding: 4px 10px; border-radius: 8px; font-weight: 600;
}
nav.topnav a:hover { background: var(--accent-soft); }
nav.topnav .spacer { flex: 1; }
h1, h2, h3, h4 { line-height: 1.25; color: #fff; margin-top: 1.6em; }
h1 { font-size: 2em; border-bottom: 1px solid var(--border); padding-bottom: .35em; }
h2 { font-size: 1.45em; border-bottom: 1px solid var(--border); padding-bottom: .3em; }
h3 { font-size: 1.15em; }
h2::before { content: "▸ "; color: var(--accent); }
a { color: var(--accent); }
p { margin: .9em 0; }
hr { border: none; border-top: 1px solid var(--border); margin: 2.4em 0; }
ul, ol { padding-left: 1.5em; }
li { margin: .35em 0; }
li > ul { margin: .2em 0; }
strong { color: #fff; }
em { color: #d8dcea; }
code {
  font-family: var(--mono); font-size: .86em; background: var(--panel-2);
  border: 1px solid var(--border); border-radius: 6px; padding: .1em .35em;
}
pre { background: var(--panel-2); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; overflow-x: auto; }
pre code { background: none; border: none; padding: 0; }
table {
  border-collapse: collapse; width: 100%; margin: 1.2em 0;
  background: var(--panel); border-radius: 10px; overflow: hidden;
}
th, td { padding: 10px 14px; text-align: left; border-bottom: 1px solid var(--border); }
th { background: var(--panel-2); color: #fff; font-weight: 600; }
tr:last-child td { border-bottom: none; }
tbody tr:hover { background: var(--accent-soft); }
blockquote {
  margin: 1.2em 0; padding: 10px 18px;
  background: var(--accent-soft); border-left: 4px solid var(--accent);
  border-radius: 0 10px 10px 0; color: #cfe0ff;
}
blockquote p { margin: .4em 0; }
input[type="checkbox"] { transform: scale(1.35); margin-right: 10px; accent-color: var(--green); }
mjx-container { overflow-x: auto; }
.status {
  display: inline-block; padding: 2px 12px; border-radius: 20px;
  font-size: .8em; font-weight: 700; background: var(--panel-2);
  border: 1px solid var(--border); color: var(--muted);
}
footer { margin-top: 4em; padding-top: 1.5em; border-top: 1px solid var(--border); color: var(--muted); font-size: .85em; text-align: center; }
"""

MATHJAX_CONFIG = """
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
    displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
    processEscapes: true
  },
  chtml: { scale: 1.05, displayAlign: 'left', displayIndent: '0em' },
  options: { skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre'] }
};
"""


def strip_front_matter(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4 :]
    return text


def tasklists(text: str) -> str:
    text = re.sub(r"(?m)^\s*- \[x\]\s+", "- <input type=\"checkbox\" checked disabled> ", text)
    text = re.sub(r"(?m)^\s*- \[ \]\s+", "- <input type=\"checkbox\" disabled> ", text)
    return text


def protect_math(text: str) -> tuple[str, list[str]]:
    placeholders: list[str] = []

    def block_sub(m):
        placeholders.append(m.group(0))
        return f"@@MATHBLOCK{len(placeholders) - 1}@@"

    def inline_sub(m):
        placeholders.append(m.group(0))
        return f"@@MATH{len(placeholders) - 1}@@"

    text = BLOCK_MATH_RE.sub(block_sub, text)
    text = INLINE_MATH_RE.sub(inline_sub, text)
    return text, placeholders


def restore_math(html: str, placeholders: list[str]) -> str:
    for i, orig in enumerate(placeholders):
        html = html.replace(f"@@MATHBLOCK{i}@@", orig)
        html = html.replace(f"@@MATH{i}@@", orig)
    return html


def make_md() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True})
    md.enable("table")
    return md


def render_page(title: str, body: str, prev: str | None, next: str | None,
                is_index: bool = False) -> str:
    nav = []
    if not is_index:
        nav.append('<a href="../modules.html">&#9776; All modules</a>')
        nav.append('<span class="crumb">/</span>')
        nav.append(f'<span class="crumb">{title}</span>')
    if prev:
        nav.append('<span class="spacer"></span>')
        nav.append(f'<a href="{prev}">&larr; Prev</a>')
    if next:
        if not prev:
            nav.append('<span class="spacer"></span>')
        nav.append(f'<a href="{next}">Next &rarr;</a>')

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{CSS}</style>
<script>{MATHJAX_CONFIG}</script>
<script id="MathJax-script" async
  src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js">
</script>
</head>
<body>
<nav class="topnav wrap">{''.join(nav)}</nav>
<main class="wrap">
{body}
<footer>Generated from markdown source &middot; math rendered by MathJax</footer>
</main>
</body>
</html>
"""


def link_progress_rows(html: str) -> str:
    src = (ROOT / "modules.md").read_text(encoding="utf-8")
    files = sorted(MODULES_DIR.glob("*.md"))
    labels = [
        m.group(1).strip()
        for m in re.finditer(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|", src, re.M)
    ]
    for f, label in zip(files, labels):
        link = f'<a href="modules/{f.stem}.html">{label}</a>'
        html = re.sub(r"<td>" + re.escape(label) + r"</td>", f"<td>{link}</td>", html)
    return html


def convert_md(path: Path, title: str, prev: str | None, next: str | None,
               is_index: bool = False) -> None:
    text = path.read_text(encoding="utf-8")
    text = strip_front_matter(text)
    text = tasklists(text)
    text, placeholders = protect_math(text)
    html = make_md().render(text)
    html = restore_math(html, placeholders)
    if is_index:
        html = link_progress_rows(html)
    page = render_page(title, html, prev, next, is_index)
    out = path.with_suffix(".html")
    out.write_text(page, encoding="utf-8")
    print(f"  -> {out.name}")


def main() -> None:
    sys.stdout.write("Converting markdown to HTML...\n")

    convert_md(
        ROOT / "modules.md",
        PAGE_TITLE,
        prev=None,
        next="modules/01-foundations-of-probability.html",
        is_index=True,
    )

    files = sorted(MODULES_DIR.glob("*.md"))
    num = len(files)
    for i, f in enumerate(files):
        m = re.match(r"(\d+)-(.*)\.md$", f.name)
        label = f.stem.replace("-", " ").title() if m is None else m.group(2).replace("-", " ").title()
        prev = f"../modules/{files[i - 1].name}"[:-3] + ".html" if i > 0 else None
        nxt = f"../modules/{files[i + 1].name}"[:-3] + ".html" if i < num - 1 else None
        convert_md(f, f"Module {m.group(1)}: {label}" if m else label, prev, nxt)

    sys.stdout.write(f"Done. Open {ROOT / 'modules.html'}\n")


if __name__ == "__main__":
    main()
