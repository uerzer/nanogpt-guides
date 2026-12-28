#!/usr/bin/env python3
"""Tiny static site generator: content/*.md -> docs/*.html (GitHub Pages).
Stdlib only. Run: python3 build.py

Agent-SEO layer (2026-12-27): Article/FAQPage JSON-LD parsed from the page
itself (HowTo only where a page has explicit numbered steps), llms.txt,
robots.txt explicitly allowing AI crawlers, canonical/OG, sitemap lastmod,
RSS feed.xml + autodiscovery, IndexNow key file. Markdown subset includes
tables, lists and fenced code (all source HTML-escaped).

Draft guard: frontmatter `status: draft-unpublished` (or unpublished/draft/
hidden) is NEVER built, listed, or sitemapped, and any stale HTML for it is
removed from docs/. `status: draft-ready` is the published state of the
live guides 01-10 and 14-16. Drafts 11-13 stay unpublished until status changes.

Calculator pages (frontmatter `type: calculator`): the fragment at
calculators/<slug>.html is injected verbatim at the {{CALCULATOR}} placeholder
(trusted local HTML/CSS/JS; markdown elsewhere stays escaped), the page gets
SoftwareApplication JSON-LD plus Dataset JSON-LD when frontmatter names a
`dataset:` CSV, and data/*.csv is copied to docs/ under the same filename.
"""
import html, json, re
from email.utils import format_datetime
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT, OUT = ROOT / "content", ROOT / "docs"
CALCULATORS, DATA = ROOT / "calculators", ROOT / "data"
REF = "https://nano-gpt.com/r/TLETYCNX"
SITE = "https://uerzer.github.io/nanogpt-guides"
SITE_NAME = "NanoGPT Guides"
INDEXNOW_KEY = "e47c269a0d192d184dcc7955ae225622"  # public by design; hosted at docs/<key>.txt
INDEX_TITLE = "NanoGPT Guides — Cheap Pay-Per-Token AI API"
INDEX_DESC = ("NanoGPT guides: uncensored and cheap LLM APIs, SillyTavern/Janitor/Cline setup, "
              "crypto top-ups, pricing. Referral: 5% off eligible usage.")
UNPUBLISHED = {"draft-unpublished", "unpublished", "draft", "hidden"}
AI_CRAWLERS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot",
               "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended",
               "Applebot-Extended", "CCBot"]
CSS = ("body{font-family:system-ui,sans-serif;max-width:760px;margin:auto;padding:24px;"
       "line-height:1.6;color:#111}a{color:#0645ad}.disc,blockquote{background:#fff8e1;"
       "border:1px solid #e6c200;padding:12px;border-radius:8px;margin:16px 0}"
       "code{background:#f2f2f2;padding:2px 5px;border-radius:4px}nav li{margin:6px 0}"
       "table{border-collapse:collapse;width:100%;margin:16px 0;font-size:.92em}"
       "th,td{border:1px solid #ccc;padding:6px 8px;text-align:left;vertical-align:top}"
       "pre{background:#f2f2f2;padding:12px;border-radius:8px;overflow-x:auto}"
       "pre code{background:none;padding:0}")


def inline(s):
    s = html.escape(s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
               r'<a href="\2" rel="sponsored noopener">\1</a>', s)
    s = re.sub(r"\[([^\]]+)\]\(([A-Za-z0-9._/-]+\.(?:html|csv))\)",
               r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def plain(s):
    """Markdown -> plain text for schema/llms.txt (no invented wording)."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    return " ".join(s.split())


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


def _cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def _is_table_sep(line):
    cells = _cells(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells)


def md_to_html(body):
    """Markdown subset: headings, paragraphs, blockquotes, tables, lists,
    fenced code, hr. All source text is HTML-escaped before inline markup."""
    out, para = [], []
    lines = body.splitlines()
    i = 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        raw = lines[i]
        line = raw.strip()
        if not line:
            flush(); i += 1; continue
        if line.startswith("```"):
            flush()
            lang = re.sub(r"[^A-Za-z0-9+_-]", "", line[3:].strip())
            code = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i]); i += 1
            i += 1  # closing fence (or EOF)
            cls = f' class="language-{lang}"' if lang else ""
            out.append(f"<pre><code{cls}>" + html.escape("\n".join(code)) + "</code></pre>")
            continue
        if "|" in line and i + 1 < len(lines) and _is_table_sep(lines[i + 1]):
            flush()
            head = _cells(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip() and "|" in lines[i]:
                rows.append(_cells(lines[i])); i += 1
            thead = "".join(f"<th>{inline(c)}</th>" for c in head)
            tbody = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in
                                  (r + [""] * len(head))[:len(head)]) + "</tr>"
                for r in rows)
            out.append(f"<table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table>")
            continue
        if re.match(r"^[-*] ", line):
            flush()
            items = []
            while i < len(lines) and re.match(r"^[-*] ", lines[i].strip()):
                items.append(lines[i].strip()[2:]); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\d+\. ", line):
            flush()
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i].strip()):
                items.append(re.sub(r"^\d+\. ", "", lines[i].strip())); i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>")
            continue
        if line.startswith("> "):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                quote.append(lines[i].strip()[2:]); i += 1
            out.append('<blockquote class="disc">' + inline(" ".join(quote)) + "</blockquote>")
            continue
        if line in ("---", "***", "___"):
            flush(); out.append("<hr>"); i += 1; continue
        if line.startswith("### "):
            flush(); out.append("<h3>" + inline(line[4:]) + "</h3>")
        elif line.startswith("## "):
            flush(); out.append("<h2>" + inline(line[3:]) + "</h2>")
        elif line.startswith("# "):
            flush(); out.append("<h1>" + inline(line[2:]) + "</h1>")
        else:
            para.append(line)
        i += 1
    flush()
    return "\n".join(out)


def faq_schema(body):
    """FAQPage only from the page's own '## FAQ' Q&A paragraphs."""
    m = re.search(r"^## FAQ\s*$(.*)", body, re.M | re.S)
    if not m:
        return None
    qa = []
    for para in m.group(1).split("\n\n"):
        q = re.match(r"\s*\*\*(.+?\?)\*\*\s*(.+)", para.strip(), re.S)
        if q and plain(q.group(2)):
            qa.append({"@type": "Question", "name": plain(q.group(1)),
                       "acceptedAnswer": {"@type": "Answer",
                                          "text": plain(q.group(2))}})
    if not qa:
        return None
    return {"@type": "FAQPage", "mainEntity": qa}


def howto_schema(title, desc, body):
    """HowTo only where the page itself has explicit '**Step N — ...**' steps
    (in one paragraph or one paragraph each)."""
    heads = list(re.finditer(r"\*\*Step (\d+) — ([^*]+)\*\*", body))
    steps = []
    for j, m in enumerate(heads):
        if int(m.group(1)) != len(steps) + 1:
            break
        end = heads[j + 1].start() if j + 1 < len(heads) else len(body)
        text = body[m.end():end].split("\n\n")[0]
        steps.append((m.group(2), text))
    if len(steps) < 2:
        return None
    return {"@type": "HowTo", "name": title, "description": desc,
            "step": [{"@type": "HowToStep", "position": i + 1,
                      "name": plain(name).rstrip("."),
                      "text": plain(text) or plain(name).rstrip(".")}
                     for i, (name, text) in enumerate(steps)]}

def calculator_schema(title, desc, url, meta, lastmod):
    """SoftwareApplication + Dataset JSON-LD for `type: calculator` pages."""
    graph = [{"@type": "SoftwareApplication", "name": title,
              "description": desc or title, "url": url,
              "applicationCategory": "FinanceApplication",
              "operatingSystem": "Web browser", "inLanguage": "en",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}]
    dataset = meta.get("dataset", "").strip()
    if dataset:
        graph.append({
            "@type": "Dataset", "name": title, "description": desc or title,
            "url": url, "inLanguage": "en", "dateModified": lastmod,
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "creator": {"@type": "Organization", "name": SITE_NAME,
                        "url": f"{SITE}/"},
            "distribution": {"@type": "DataDownload",
                             "encodingFormat": "text/csv",
                             "contentUrl": f"{SITE}/{dataset}"}})
    return graph


def json_ld(graph):
    payload = json.dumps({"@context": "https://schema.org", "@graph": graph},
                         ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{payload}</script>'


def page(title, desc, body, slug="", schema=None):
    url = f"{SITE}/{slug + '.html' if slug else ''}"
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<meta name=\"google-site-verification\" content=\"wJdQIY10TesEgdiRXyG77u6a6mQNwqGz-KgCz8QKVM0\" />"
            f"<title>{html.escape(title)}</title>"
            f"<meta name=\"description\" content=\"{html.escape(desc)}\">"
            f"<link rel=\"canonical\" href=\"{url}\">"
            f"<meta property=\"og:title\" content=\"{html.escape(title)}\">"
            f"<meta property=\"og:description\" content=\"{html.escape(desc)}\">"
            f"<meta property=\"og:url\" content=\"{url}\">"
            f"<meta property=\"og:site_name\" content=\"{SITE_NAME}\">"
            f"<meta property=\"og:type\" content=\"{'article' if slug else 'website'}\">"
            "<meta name=\"twitter:card\" content=\"summary\">"
            f"<link rel=\"alternate\" type=\"application/rss+xml\" title=\"{SITE_NAME} RSS\" href=\"{SITE}/feed.xml\">"
            + (json_ld(schema) if schema else "")
            + f"<style>{CSS}</style></head><body>{body}"
            "<footer><p class=\"disc\">Affiliate disclosure: referral links give you 5% off "
            "eligible NanoGPT usage and earn the author 10% of eligible usage charges and 5% "
            "of paid subscriptions, at no extra cost to you. Prices checked 2026-12-26 and "
            "change — verify on nano-gpt.com before topping up.</p><p><a href=\"feed.xml\">RSS feed</a></p></footer>"
            "</body></html>\n")


def main():
    OUT.mkdir(exist_ok=True)
    datasets = sorted(DATA.glob("*.csv")) if DATA.exists() else []
    for csv_path in datasets:  # dataset source -> docs/, same filename
        (OUT / csv_path.name).write_bytes(csv_path.read_bytes())
    parsed, skipped = [], []
    for path in sorted(CONTENT.glob("*.md")):
        meta, body = parse(path)
        slug = meta.get("slug", path.stem)
        if meta.get("status", "").strip().lower() in UNPUBLISHED:
            skipped.append(slug)
            stale = OUT / f"{slug}.html"
            if stale.exists():
                stale.unlink()
            continue
        title = meta.get("title", slug)
        desc = meta.get("description", "")
        if not desc:
            for para in body.split("\n\n"):
                t = " ".join(para.split())
                if t and not t.startswith(("#", ">", "-", "|")):
                    desc = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t).replace("**", "")[:155].rsplit(" ", 1)[0]
                    break
        lastmod = datetime.fromtimestamp(
            path.stat().st_mtime, timezone.utc).strftime("%Y-%m-%d")
        parsed.append((slug, title, desc, body, lastmod, meta))
    guides = [(s, t) for s, t, d, b, lm, m in parsed]
    for i, (slug, title, desc, body, lastmod, meta) in enumerate(parsed):
        url = f"{SITE}/{slug}.html"
        rel = [parsed[(i + k) % len(parsed)] for k in (1, 2, 3)]
        related = "<h2>Related guides</h2><ul>" + "".join(
            f'<li><a href="{r[0]}.html">{html.escape(r[1])}</a></li>' for r in rel) + "</ul>"
        crumb = (f'<nav aria-label="breadcrumb"><a href="index.html">{SITE_NAME}</a>'
                 f' &rsaquo; {html.escape(title)}</nav>')
        html_body = crumb + md_to_html(body) + related + '\n<p><a href="index.html">← All guides</a></p>'
        if meta.get("type", "").strip().lower() == "calculator":
            fragment_path = CALCULATORS / f"{slug}.html"
            if not fragment_path.exists():
                raise SystemExit(f"calculator page {slug}: missing fragment {fragment_path}")
            fragment = fragment_path.read_text(encoding="utf-8")
            if "{{CALCULATOR}}" not in html_body:
                raise SystemExit(f"calculator page {slug}: no {{{{CALCULATOR}}}} placeholder")
            html_body = html_body.replace("<p>{{CALCULATOR}}</p>", fragment)
            html_body = html_body.replace("{{CALCULATOR}}", fragment)
        graph = [
            {"@type": "Article", "headline": title, "description": desc or title,
             "url": url, "mainEntityOfPage": url, "inLanguage": "en",
             "dateModified": lastmod,
             "publisher": {"@type": "Organization", "name": SITE_NAME, "url": f"{SITE}/"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": SITE_NAME, "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": title, "item": url}]},
        ]
        for extra in (faq_schema(body), howto_schema(title, desc or title, body)):
            if extra:
                graph.append(extra)
        if meta.get("type", "").strip().lower() == "calculator":
            graph.extend(calculator_schema(title, desc, url, meta, lastmod))
        (OUT / f"{slug}.html").write_text(
            page(title, desc or title, html_body, slug, graph), encoding="utf-8")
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
    index_schema = [{"@type": "WebSite", "name": SITE_NAME, "url": f"{SITE}/",
                     "description": INDEX_DESC, "inLanguage": "en"},
                    {"@type": "ItemList", "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "name": t,
                         "url": f"{SITE}/{s}.html"} for i, (s, t) in enumerate(guides)]}]
    (OUT / "index.html").write_text(page(
        INDEX_TITLE, INDEX_DESC, index_body, schema=index_schema), encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    newest = max(lm for s, t, d, b, lm, m in parsed)
    urls = [(f"{SITE}/", newest)] + [(f"{SITE}/{s}.html", lm)
                                      for s, t, d, b, lm, m in parsed]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc><lastmod>{lm}</lastmod></url>\n"
                  for u, lm in urls) + "</urlset>\n",
        encoding="utf-8")
    robots = "".join(f"User-agent: {bot}\nAllow: /\n\n" for bot in AI_CRAWLERS)
    robots += f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n"
    (OUT / "robots.txt").write_text(robots, encoding="utf-8")
    llms = [f"# {SITE_NAME}", "",
            f"> {INDEX_DESC} Independent guides about NanoGPT (nano-gpt.com), a "
            "pay-per-token API aggregator. Affiliate disclosure: referral links give "
            "readers 5% off eligible NanoGPT usage and earn the author 10% of eligible "
            "usage charges and 5% of paid subscriptions, at no extra cost to the reader. "
            "Prices were checked 2026-12-26 and change — verify on nano-gpt.com.", "",
            "## Guides", ""]
    llms += [f"- [{t}]({SITE}/{s}.html): {d}" for s, t, d, b, lm, m in parsed]
    llms += ["", "## Optional", ""]
    llms += [f"- [Dataset: {c.name}]({SITE}/{c.name}): CSV dataset, CC BY 4.0"
             for c in datasets]
    llms += [f"- [Sitemap]({SITE}/sitemap.xml): all published guides",
             f"- [RSS feed]({SITE}/feed.xml): new and updated guides",
             f"- [NanoGPT referral]({REF}): 5% off eligible usage (affiliate link)", ""]
    (OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
    items = "".join(
        "<item><title>" + html.escape(t) + "</title>"
        f"<link>{SITE}/{s}.html</link><guid isPermaLink=\"true\">{SITE}/{s}.html</guid>"
        "<pubDate>" + format_datetime(
            datetime.strptime(lm, "%Y-%m-%d").replace(tzinfo=timezone.utc)) + "</pubDate>"
        "<description>" + html.escape(d or t) + "</description></item>\n"
        for s, t, d, b, lm, m in parsed)
    (OUT / "feed.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0"><channel>'
        f"<title>{html.escape(SITE_NAME)}</title><link>{SITE}/</link>"
        f"<description>{html.escape(INDEX_DESC)}</description>"
        f"<language>en</language>{items}</channel></rss>\n",
        encoding="utf-8")
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY + "\n", encoding="utf-8")
    print(f"Built {len(guides)} guides + index + sitemap + robots + llms.txt + feed.xml "
          f"+ IndexNow key file into {OUT}")
    if skipped:
        print(f"Skipped unpublished drafts (not built/listed/sitemapped): {', '.join(skipped)}")


if __name__ == "__main__":
    main()
