#!/usr/bin/env python3
"""Render legal-src/*.md into <page>/index.html (privacy-policy, terms, support).

Uses the `markdown` package when it is installed, otherwise a small built-in
converter that covers what these pages use (headings, paragraphs, lists,
bold, italics, links). Run from anywhere:  python3 tools/build_legal.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://misbaha.tappstudio.in"
PAGES = {
    "privacy-policy": "Privacy Policy",
    "terms": "Terms of Use",
    "support": "Support and Data Deletion",
}

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} | Misbaha</title>
<meta name="description" content="{title} for Misbaha Tasbih Counter by tappStudio.">
<meta name="robots" content="noindex">
<link rel="canonical" href="{site}/{slug}/">
<meta name="theme-color" content="#121213">
<meta name="color-scheme" content="dark">
<link rel="icon" href="/assets/favicon-48.png" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:ital,wght@0,500;0,700;1,300&family=Red+Hat+Text:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/legal.css">
</head>
<body>
<header class="bar"><a href="/"><img src="/assets/icon-192.webp" alt="" width="34" height="34">Misbaha</a>
<nav><a href="/privacy-policy/">Privacy</a><a href="/terms/">Terms</a><a href="/support/">Support</a></nav></header>
<main class="doc">
{body}
</main>
<footer class="foot">&copy; 2026 <a href="https://tappstudio.in">tappStudio</a> &middot; <a href="mailto:tappstudio.in@gmail.com">tappstudio.in@gmail.com</a></footer>
</body>
</html>
"""


def _inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", text).lower()).strip("-")


def mini_markdown(src: str) -> str:
    out, para, lst = [], [], None

    def flush_para():
        if para:
            out.append("<p>" + "<br>\n".join(_inline(l) for l in para) + "</p>")
            para.clear()

    def close_list():
        nonlocal lst
        if lst:
            out.append(f"</{lst}>")
            lst = None

    for raw in src.splitlines():
        line = raw.rstrip()
        if not line.strip():
            flush_para(); close_list(); continue
        h = re.match(r"^(#{1,6})\s+(.*)$", line)
        ul = re.match(r"^\s*[-*]\s+(.*)$", line)
        ol = re.match(r"^\s*\d+[.)]\s+(.*)$", line)
        if h:
            flush_para(); close_list()
            n, text = len(h.group(1)), _inline(h.group(2))
            out.append(f'<h{n} id="{_slug(text)}">{text}</h{n}>')
        elif ul or ol:
            flush_para()
            kind = "ul" if ul else "ol"
            if lst != kind:
                close_list(); out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{_inline((ul or ol).group(1))}</li>")
        elif lst and raw.startswith(("  ", "\t")):
            out[-1] = out[-1][:-5] + " " + _inline(line.strip()) + "</li>"
        else:
            close_list(); para.append(line.strip())
    flush_para(); close_list()
    return "\n".join(out)


def convert(src: str) -> str:
    try:
        import markdown  # type: ignore
    except ImportError:
        return mini_markdown(src)
    md = markdown.Markdown(extensions=["tables", "nl2br", "toc", "sane_lists"])
    body = md.convert(src)
    body = re.sub(r"<table>", '<div class="table"><table>', body)
    return body.replace("</table>", "</table></div>")


def render(slug: str, title: str) -> None:
    body = convert((ROOT / "legal-src" / f"{slug}.md").read_text(encoding="utf-8"))
    out = ROOT / slug / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(TEMPLATE.format(title=html.escape(title), site=SITE, slug=slug, body=body), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    for slug, title in PAGES.items():
        render(slug, title)
