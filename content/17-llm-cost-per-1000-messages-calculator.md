---
title: "LLM Cost per 1,000 Messages Calculator — NanoGPT Prices Worked Out"
slug: 17-llm-cost-per-1000-messages-calculator
target_keyword: llm cost per 1000 messages calculator
status: draft-ready
type: calculator
dataset: llm-cost-per-1000-messages.csv
description: "Free calculator: cost per message, per 1,000 messages and per month for five NanoGPT-listed models, with a downloadable CC BY 4.0 CSV dataset. Prices checked 2026-12-27."
referral_link: "https://nano-gpt.com/r/TLETYCNX"
---

# LLM Cost per 1,000 Messages Calculator

> Disclosure: links marked referral give you 5% off eligible NanoGPT usage and earn the author 10% of eligible usage charges. Prices below are vendor-listed on nano-gpt.com/pricing, checked 2026-12-27; they change — check current pricing before topping up.

**Short answer:** at a typical chat message of about 1,500 input tokens in and 600 output tokens back — the basis NanoGPT itself uses for its estimates — 1,000 messages cost roughly **$0.64 on DeepSeek V4.1 Flash 1214 Uncensored, $13.50 on Gemini 4 Neon, $18.00 on Claude Opus 5.5, or $36.00 on GPT 6.3 Astra**, before any referral discount. Change the model, token counts, or messages per day below and the numbers update instantly, in your browser — nothing is sent anywhere.

**[Get 5% off eligible NanoGPT usage →](https://nano-gpt.com/r/TLETYCNX)**

{{CALCULATOR}}

## Method and formula

Cost per message = (input tokens × input price + output tokens × output price) ÷ 1,000,000, where prices are USD per 1M tokens. Cost per 1,000 messages is that figure × 1,000. The monthly figure assumes 30 days at your messages-per-day rate. Worked example, the default above: DeepSeek V4.1 Flash 1214 Uncensored at $0.165 input / $0.66 output per 1M tokens gives (1,500 × 0.165 + 600 × 0.66) ÷ 1,000,000 = $0.0006435 per message, $0.64 per 1,000 messages, and about $0.58 a month at 30 messages a day.

The referral toggle applies the 5% referral discount to eligible usage only. NanoGPT's terms exclude some routes (provider-pinned/caching-mode and TEE/Private Mode requests), so leave it off unless you know your usage qualifies — that is why it defaults to off.

Two comparisons need their caveats read, not skipped. NanoGPT Pro ($12/month, optional) covers included open models only; closed models such as Claude, GPT, and Gemini still bill from your prepaid balance, so "$X vs $12 Pro" is only a like-for-like saving if the model you picked is actually included in Pro. The OpenRouter figure is a **fee-only** equivalent: it adds OpenRouter's 5.5% standard card top-up fee (at last check, 2026-12-26) to the same spend, as if token prices were identical. They are not — token prices differ per model in both directions between the two services — so treat that line as the cost of the fee alone, not a quote for the same model on OpenRouter.

## Download the dataset

The table behind this calculator is available as a CSV: [llm-cost-per-1000-messages.csv](llm-cost-per-1000-messages.csv) — model, input/output USD per 1M tokens, the typical-message token counts, cost per message, per 1,000 messages, and per month at 30 messages a day, plus the prices-checked date and source for every row.

Dataset licence: this dataset is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may reuse it, including commercially, with attribution to NanoGPT Guides and a link back to this page. The underlying prices are vendor-listed figures, not the author's own measurements.

## Sources and dates

- Model prices: vendor-listed on nano-gpt.com/pricing, checked 2026-12-27, as worked through in [how much NanoGPT costs per 1,000 messages](14-nanogpt-cost-per-1000-messages.html). Prices change — verify on the vendor page before topping up.
- Typical message (1,500 input + 600 output tokens): the vendor's own estimate basis, not a measured average of your chats. Long contexts re-send history as input tokens, so real cost per message in a long roleplay or coding session can be several times the default.
- NanoGPT Pro $12/month, included open models only, closed models billed from balance: see [is NanoGPT Pro worth it](10-nanogpt-pro-worth-it.html).
- OpenRouter 5.5% standard card top-up fee, at last check 2026-12-26, and token prices differing per model in both directions: see [NanoGPT vs OpenRouter](02-nanogpt-vs-openrouter.html).
- Referral discount: 5% off eligible usage; exclusions exist, per NanoGPT's terms.

## FAQ

**How much does 1,000 LLM messages cost?** It depends almost entirely on the model: at 1,500 input + 600 output tokens per message, about $0.64 per 1,000 messages on DeepSeek V4.1 Flash 1214 Uncensored, $13.50 on Gemini 4 Neon, $18.00 on Claude Opus 5.5, and $36.00 on GPT 6.3 Astra, at vendor-listed prices checked 2026-12-27 and before any referral discount.

**How is cost per message calculated?** (Input tokens × input price + output tokens × output price) ÷ 1,000,000, with prices in USD per 1M tokens. Multiply by 1,000 for the per-1,000-messages figure, or by messages per day × 30 for a monthly estimate.

**Does the 5% referral discount apply to every model?** No — it applies to eligible usage only, and NanoGPT's terms exclude some request types such as provider-pinned/caching-mode and TEE/Private Mode requests. The calculator's toggle defaults to off for that reason.

**Is pay-as-you-go cheaper than a $20/month subscription?** At 30 typical messages a day, every model in the table except GPT 6.3 Astra ($32.40/month) comes in under $20/month, and the DeepSeek rows are under $1/month. A subscription can still win for heavy flagship use or bundled features — the comparison is arithmetic, not a verdict.

**Can I reuse the CSV dataset?** Yes, under CC BY 4.0: reuse it, including commercially, with attribution to NanoGPT Guides and a link back to this page. Prices were checked 2026-12-27 and change, so re-check the source column before relying on a row.

**Is this affiliated?** Yes — disclosed at the top. Referral links give you 5% off eligible usage and earn the author 10% of eligible usage charges, at no extra cost to you.

## Keep reading

- [how much NanoGPT costs per 1,000 messages](14-nanogpt-cost-per-1000-messages.html)
- [is the $12 Pro plan worth it](10-nanogpt-pro-worth-it.html)
- [NanoGPT vs OpenRouter: fees compared](02-nanogpt-vs-openrouter.html)

**[Start with a small top-up →](https://nano-gpt.com/r/TLETYCNX)**
