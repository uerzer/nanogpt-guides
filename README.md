# NanoGPT Guides

Static site: source guides in `content/`, generated HTML in `docs/`
(served by GitHub Pages). No framework, Python stdlib only.

## Build

```bash
python3 build.py   # content/*.md -> docs/index.html + docs/<slug>.html
```

Edit a guide in `content/`, rebuild, commit both source and `docs/`.

## Publish (GitHub Pages)

Repo Settings → Pages → Build and deployment: **Deploy from a branch**,
branch `main`, folder `/docs`. Site: https://uerzer.github.io/nanogpt-guides/

## Disclosure

Guides contain referral links (https://nano-gpt.com/r/TLETYCNX): readers get
5% off eligible NanoGPT usage; the author earns 10% of eligible usage charges
and 5% of paid subscriptions, at no extra cost to readers. Prices were
checked 2026-12-26 and change — verify on nano-gpt.com before topping up.
