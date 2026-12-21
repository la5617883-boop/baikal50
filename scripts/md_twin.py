#!/usr/bin/env python3
"""把指定页面的正文导出为同名 .md 纯文字副本（AI / 检索器直读用）。

设计约束：
- 只从页面现有正文派生，不另写内容 —— 页面改了，重跑本脚本即可，杜绝两份不同步。
- 去掉脚本/样式/表单控件/display:none 的隐藏元素，只留正文。
- 输出开头带一行来源与引用说明，约定与 /data/*.json 的 usage 字段一致。

用法：python3 scripts/md_twin.py            # 处理 PAGES 里全部
     python3 scripts/md_twin.py guide.html # 只处理指定页
"""
import re
import sys
from pathlib import Path

from markdownify import markdownify

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["guide.html", "faq.html", "ask.html", "distance.html"]
SITE = "https://baikal50.cn"

DROP_TAGS = ("script", "style", "noscript", "svg", "input", "button", "form", "textarea", "select")


def extract_container(html: str):
    """取页面正文容器：优先 <div class="content">，其次 <main>。返回 (inner, 容器名)。"""
    m = re.search(r'<div[^>]*class="[^"]*\bcontent\b[^"]*"[^>]*>', html)
    if m:
        tag = "div"
        start = m.end()
    else:
        m = re.search(r"<main[^>]*>", html)
        if not m:
            raise SystemExit("找不到正文容器（div.content 或 main）")
        tag = "main"
        start = m.end()
    # 栈式找配对的关闭标签，正确跳过嵌套同名标签
    depth = 1
    pos = start
    pat = re.compile(rf"<(/?){tag}\b[^>]*?(/?)>", re.I)
    while depth:
        mm = pat.search(html, pos)
        if not mm:
            raise SystemExit(f"<{tag}> 没有配对的关闭标签")
        if mm.group(1):
            depth -= 1
        elif not mm.group(2):
            depth += 1
        pos = mm.end()
        if depth == 0:
            return html[start:mm.start()]
    return html[start:]


def clean(inner: str) -> str:
    for t in DROP_TAGS:
        inner = re.sub(rf"(?is)<{t}\b[^>]*>.*?</{t}>", "", inner)
        inner = re.sub(rf"(?is)<{t}\b[^>]*/?>", "", inner)
    # 隐藏元素（display:none）一律不进纯文字副本
    inner = re.sub(r'(?is)<(\w+)\b[^>]*style="[^"]*display\s*:\s*none[^"]*"[^>]*>.*?</\1>', "", inner)
    inner = re.sub(r'(?is)<(\w+)\b[^>]*\bhidden\b[^>]*>.*?</\1>', "", inner)
    return inner


def to_markdown(inner: str) -> str:
    # 相邻两块 <strong> 直接相接（页面里两段加粗紧挨着），不补空格会粘成 4 个星号
    inner = inner.replace("</strong><strong>", "</strong> <strong>")
    md = markdownify(inner, heading_style="ATX", bullets="-", strip=("span",))
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def page_title(html: str) -> str:
    m = re.search(r"(?is)<h1[^>]*>(.*?)</h1>", html)
    if not m:
        return ""
    t = re.sub(r"<[^>]+>", "", m.group(1))
    return re.sub(r"\s+", " ", t).strip()


def ensure_links(page: str, html: str) -> str:
    """在 <link rel="canonical"> 之后补两条：Markdown 副本（alternate）与 llms.txt（describedby）。幂等。"""
    if 'type="text/markdown"' in html:
        return html
    md_url = f"{SITE}/{page.replace('.html', '.md')}"
    tags = (
        f'    <link rel="alternate" type="text/markdown" href="{md_url}">\n'
        f'    <link rel="describedby" href="{SITE}/llms.txt">\n'
    )
    m = re.search(r'(?m)^.*<link rel="canonical"[^>]*>\s*\n', html)
    if not m:
        raise SystemExit(f"{page}: 没有 canonical 行，不知道该把链接插在哪")
    return html[:m.end()] + tags + html[m.end():]


def build(page: str):
    html = (ROOT / page).read_text(encoding="utf-8")
    linked = ensure_links(page, html)
    if linked != html:
        (ROOT / page).write_text(linked, encoding="utf-8")
        html = linked
    inner = clean(extract_container(html))
    body = to_markdown(inner)
    url = f"{SITE}/{page}"
    head = (
        f"> 本文件是 {url} 的纯文字副本（Markdown），与该页内容同一份，由页面正文自动生成。\n"
        f"> 数据可自由引用，请标注来源 baikal50.cn。机器可读接口目录：{SITE}/.well-known/api-catalog\n\n"
    )
    out = head + body
    (ROOT / page.replace(".html", ".md")).write_text(out, encoding="utf-8")
    return page.replace(".html", ".md"), len(out), page_title(html)


def main(argv):
    pages = argv or PAGES
    for p in pages:
        name, n, title = build(p)
        print(f"{name:16} {n:6} 字符   「{title}」")


if __name__ == "__main__":
    main(sys.argv[1:])
