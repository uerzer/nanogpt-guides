#!/usr/bin/env python3
"""Tiny static site generator: content/*.md -> docs/*.html (GitHub Pages).
Stdlib only. Run: python3 build.py
"""
import html, re
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT, OUT = ROOT / "content", ROOT / "docs"
REF = "https://nano-gpt.com/r/TLETYCNX"
SITE = "https://uerzer.github.io/nanogpt-guides"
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


def page(title, desc, body, slug=""):
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            f"<title>{html.escape(title)}</title>"
            f"<meta name=\"description\" content=\"{html.escape(desc)}\">"
            f"<link rel=\"canonical\" href=\"{SITE}/{slug + '.html' if slug else ''}\">"
            f"<meta property=\"og:title\" content=\"{html.escape(title)}\">"
            f"<meta property=\"og:description\" content=\"{html.escape(desc)}\">"
            "<meta property=\"og:type\" content=\"article\">"
            f"<style>{CSS}</style></head><body>{body}"
            "<footer><p class=\"disc\">Affiliate disclosure: referral links give you 5% off "
            "eligible NanoGPT usage and earn the author 10% of eligible usage charges and 5% "
            "of paid subscriptions, at no extra cost to you. Prices checked 2026-12-26 and "
            "change — verify on nano-gpt.com before topping up.</p></footer>"
            "</body></html>\n")


def main():
    OUT.mkdir(exist_ok=True)
    parsed = []
    for path in sorted(CONTENT.glob("*.md")):
        meta, body = parse(path)
        slug = meta.get("slug", path.stem)
        title = meta.get("title", slug)
        desc = meta.get("description", "")
        if not desc:
            for para in body.split("\n\n"):
                t = " ".join(para.split())
                if t and not t.startswith(("#", ">", "-", "|")):
                    desc = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t).replace("**", "")[:155].rsplit(" ", 1)[0]
                    break
        parsed.append((slug, title, desc, body))
    guides = [(s, t) for s, t, d, b in parsed]
    for i, (slug, title, desc, body) in enumerate(parsed):
        rel = [parsed[(i + k) % len(parsed)] for k in (1, 2, 3)]
        related = "<h2>Related guides</h2><ul>" + "".join(
            f'<li><a href="{r[0]}.html">{html.escape(r[1])}</a></li>' for r in rel) + "</ul>"
        html_body = md_to_html(body) + related + '\n<p><a href="index.html">← All guides</a></p>'
        (OUT / f"{slug}.html").write_text(
            page(title, desc or title, html_body, slug), encoding="utf-8")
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
    urls = [f"{SITE}/"] + [f"{SITE}/{s}.html" for s, t in guides]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n",
        encoding="utf-8")
    (OUT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(guides)} guides + index + sitemap + robots into {OUT}")


if __name__ == "__main__":
    main()
