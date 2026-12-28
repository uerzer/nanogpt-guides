---
title: "How Much Does NanoGPT Cost? Cost per 1,000 Messages, Worked Out"
slug: 14-nanogpt-cost-per-1000-messages
target_keyword: how much does nanogpt cost
status: draft-ready
referral_link: "https://nano-gpt.com/r/TLETYCNX"
---

# How Much Does NanoGPT Cost? Cost per 1,000 Messages, Worked Out

> Disclosure: links marked referral give you 5% off eligible NanoGPT usage and earn the author 10% of eligible usage charges. Prices below are vendor-listed on nano-gpt.com/pricing, checked 2026-12-27; they change — check current pricing before topping up.

**Short answer:** NanoGPT has no required subscription: you top up a prepaid balance (from $0.10 in crypto or $1 by card, per the vendor) and pay per token. On a typical chat message — about 1,500 input tokens in, 600 output tokens back, the basis NanoGPT itself uses for its estimates — 1,000 messages cost roughly **$0.64 on DeepSeek V4.1 Flash 1214 Uncensored, $13.50 on Gemini 4 Neon, $18 on Claude Opus 5.5, or $36 on GPT 6.3 Astra**, before any referral discount. Model choice, not message count, is what moves your bill.

**[Get 5% off eligible NanoGPT usage →](https://nano-gpt.com/r/TLETYCNX)**

## The cost table (calculator-as-table)

Prices are USD per 1M tokens, vendor-listed 2026-12-27. The per-1,000-messages column is arithmetic on those prices, not a vendor quote: (1,500 × input price + 600 × output price) ÷ 1,000,000, times 1,000 messages.

| Model | Input / 1M | Output / 1M | Per message* | Per 1,000 messages* | 30 msgs/day for a month* |
| --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash 1214 | $0.142 | $0.57 | $0.0006 | $0.56 | $0.50 |
| DeepSeek V4.1 Flash 1214 Uncensored | $0.165 | $0.66 | $0.0006 | $0.64 | $0.58 |
| Gemini 4 Neon | $3.00 | $15.00 | $0.0135 | $13.50 | $12.15 |
| Claude Opus 5.5 | $4.00 | $20.00 | $0.0180 | $18.00 | $16.20 |
| GPT 6.3 Astra | $8.00 | $40.00 | $0.0360 | $36.00 | $32.40 |

\* Illustrative, at 1,500 input + 600 output tokens per message. Long roleplay contexts, pasted documents, and reasoning models use far more input tokens per message, so your real cost per message can be several times this. Check current pricing on the vendor page before relying on any row.

## How to run your own numbers

**Step 1 — find your real token counts.** NanoGPT's usage page shows what you spent per model. Divide a day's spend by that day's messages to get your true cost per message, which beats any table, including this one.

**Step 2 — apply the formula to any model.** Cost per message = (input tokens × input price + output tokens × output price) ÷ 1,000,000. A token is roughly three-quarters of a word, per the vendor's own explainer.

**Step 3 — subtract the referral discount if it applies.** Signing up through a referral link takes 5% off eligible usage. NanoGPT's terms exclude some routes (provider-pinned/caching-mode and TEE/Private Mode requests), so do not assume every row above gets 5% off.

**Step 4 — compare against the optional subscription honestly.** NanoGPT Pro was listed at $12/month on 2026-12-27, covering included open-weight models with a weekly allowance that resets Mondays 00:00 UTC; most closed models, video, voice, and web search are billed from balance instead. If your pay-as-you-go spend on included models is under $12/month, the subscription is not saving you money. Check current pricing and the included-model list before subscribing.

## Where the bill actually comes from

Three things dominate. First, context length: every message in a long chat re-sends the history as input tokens, so message 100 costs more than message 1 on the same model. Second, output length: output tokens usually cost 3–5× input tokens on the rows above, so "answer in detail" is a billing instruction as much as a style one. Third, model tier: the gap between the cheapest and flagship rows above is about 60×, dwarfing any discount or top-up optimisation.

## FAQ

**Do I need a subscription?** No. Pay-as-you-go from a prepaid balance; Pro is optional.

**What is the smallest top-up?** The vendor lists $0.10 in crypto or $1 by card for a first top-up (checked 2026-12-27). Check current pricing and minimums before paying.

**How does the 5% discount work?** Sign up through the referral link; eligible usage is discounted automatically. Some request types are excluded by NanoGPT's terms.

**Is this affiliated?** Yes — disclosed at the top. The author earns 10% of eligible usage charges; it costs you nothing extra, you pay less on eligible usage.

## Keep reading

- [cheapest uncensored models](01-cheapest-uncensored-llm-api.html)
- [is the $12 Pro plan worth it](10-nanogpt-pro-worth-it.html)
- [using flagship models without a subscription](15-claude-api-pay-as-you-go-no-subscription.html)
- [call the API from your own code](16-nanogpt-api-python-how-to.html)

**[Start with a small top-up →](https://nano-gpt.com/r/TLETYCNX)**
