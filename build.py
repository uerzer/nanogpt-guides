#!/usr/bin/env python3
"""Tiny static site generator: content/*.md -> docs/*.html (GitHub Pages).
Stdlib only. Run: python3 build.py
"""
import html, re
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT, OUT = ROOT / "content", ROOT / "docs"
REF = "https://nano-gpt.com/r/TLETYCNX"
CSS = ("body{font-family:system-ui,sans-serif;max-width:760px;margin:auto;padding:24px;"
       "line-height:1.6;color:#111}a{color:#0645ad}.disc,blockquote{background:#fff8e1;"
       "border:1px solid #e6c200;padding:12px;border-radius:8px;margin:16px 0}"
       "code{background:#f2f2f2;padding:2px 5px;border-radius:4px}nav li{margin:6px 0}")


def inline(s):
    s = html.escape(s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
               r'<a href="\2" rel="sponsored noopener">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        head, body = text[3:].split("---", 1)
        for line in head.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
    return meta, body.strip()


def md_to_html(body):
    out, para = [], []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    for line in body.splitlines():
        line = line.strip()
        if not line:
            flush()
        elif line.startswith("### "):
            flush(); out.append("<h3>" + inline(line[4:]) + "</h3>")
        elif line.startswith("## "):
            flush(); out.append("<h2>" + inline(line[3:]) + "</h2>")
        elif line.startswith("# "):
            flush(); out.append("<h1>" + inline(line[2:]) + "</h1>")
        elif line.startswith("> "):
            flush(); out.append('<blockquote class="disc">' + inline(line[2:]) + "</blockquote>")
        else:
            para.append(line)
    flush()
    return "\n".join(out)


def page(title, desc, body):
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            f"<title>{html.escape(title)}</title>"
            f"<meta name=\"description\" content=\"{html.escape(desc)}\">"
            f"<style>{CSS}</style></head><body>{body}"
            "<footer><p class=\"disc\">Affiliate disclosure: referral links give you 5% off "
            "eligible NanoGPT usage and earn the author 10% of eligible usage charges and 5% "
            "of paid subscriptions, at no extra cost to you. Prices checked 2026-12-26 and "
            "change — verify on nano-gpt.com before topping up.</p></footer>"
            "</body></html>\n")


def main():
    OUT.mkdir(exist_ok=True)
    guides = []
    for path in sorted(CONTENT.glob("*.md")):
        meta, body = parse(path)
        slug = meta.get("slug", path.stem)
        title = meta.get("title", slug)
        guides.append((slug, title))
        html_body = md_to_html(body) + '\n<p><a href="index.html">← All guides</a></p>'
        (OUT / f"{slug}.html").write_text(
            page(title, title, html_body), encoding="utf-8")
    nav = "".join(f'<li><a href="{s}.html">{html.escape(t)}</a></li>' for s, t in guides)
    index_body = (
        "<h1>NanoGPT Guides</h1>"
        "<p class=\"disc\">Affiliate disclosure: referral links on this page give you 5% off "
        "eligible NanoGPT usage and earn the author 10% of eligible usage charges and 5% of "
        "paid subscriptions, at no extra cost to you. Prices were checked 2026-12-26 and "
        "change — verify on nano-gpt.com before topping up.</p>"
        f"<p><a href=\"{REF}\" rel=\"sponsored noopener\"><strong>"
        "Get 5% off eligible NanoGPT usage →</strong></a></p>"
        f"<nav><ul>{nav}</ul></nav>")
    (OUT / "index.html").write_text(page(
        "NanoGPT Guides — Cheap Pay-Per-Token AI API",
        "NanoGPT guides: uncensored and cheap LLM APIs, SillyTavern/Janitor/Cline setup, "
        "crypto top-ups, pricing. Referral: 5% off eligible usage.",
        index_body), encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built {len(guides)} guides + index into {OUT}")


if __name__ == "__main__":
    main()
