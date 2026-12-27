---
title: "How to Use the NanoGPT API in Python (OpenAI SDK, Two Lines Changed)"
slug: 16-nanogpt-api-python-how-to
target_keyword: nanogpt api python
status: draft-ready
referral_link: "https://nano-gpt.com/r/TLETYCNX"
---

# How to Use the NanoGPT API in Python (OpenAI SDK, Two Lines Changed)

> Disclosure: links marked referral give you 5% off eligible NanoGPT usage and earn the author 10% of eligible usage charges. Prices and model IDs change — check current pricing and the models page on nano-gpt.com before building on them (checked 2026-12-27).

NanoGPT's text API is OpenAI-compatible: install the OpenAI Python SDK, set `base_url` to `https://api.nano-gpt.com/api/v1`, use your NanoGPT key, and pick a model ID. That is the whole migration from OpenAI-style code. Switching between DeepSeek, Claude, GPT, Gemini, or an uncensored open model afterwards is changing one string, billed per token from one prepaid balance — no subscription required.

**[Get 5% off eligible NanoGPT usage →](https://nano-gpt.com/r/TLETYCNX)**

## Before you start

| You need | Where it comes from |
| --- | --- |
| A NanoGPT account | Sign up through the referral link for 5% off eligible usage |
| A balance | Top up from $0.10 in crypto or $1 by card (vendor-listed, checked 2026-12-27) |
| An API key | Create one on the API page; no email needed, per the vendor |
| Python + the OpenAI SDK | `pip install openai` |

## Step by step

**Step 1 — store the key in an environment variable.** Never hardcode it, commit it, or ship it in browser or mobile code. Anyone with the key spends your balance.

**Step 2 — create the client with NanoGPT's base URL.**

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.nano-gpt.com/api/v1",
    api_key=os.environ["NANOGPT_API_KEY"],
)
```

**Step 3 — make a first call with a cheap model.** DeepSeek V4.1 Flash 1214 Uncensored was listed at $0.165/$0.66 per 1M tokens on 2026-12-27, so a test call costs a fraction of a cent. Copy the exact model ID from the models page — IDs change as models are added.

```python
reply = client.chat.completions.create(
    model="deepseek/deepseek-v4.1-flash-1214-uncensored",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(reply.choices[0].message.content)
```

**Step 4 — switch models by changing the string.** The same client calls a flagship or a budget model; only the `model` value and the per-token price change. List available IDs programmatically with `GET /api/v1/models` (add `?detailed=true` for pricing and context limits, per the vendor docs).

**Step 5 — cap your spend before you scale.** Set a daily limit on the key if your account offers it, keep `max_tokens` sane, and watch the usage page after the first real run. Long contexts re-send history as input tokens on every call, which is where surprise bills come from.

## Troubleshooting

**401 / authentication errors:** the key is missing, mistyped, or not in the environment the script actually runs in. Print only whether the variable exists, never the key itself.

**Model not found:** the ID is stale or mistyped. Re-copy it from the models page or the models endpoint rather than guessing.

**Empty or odd reasoning output in some clients:** the vendor docs note a legacy base URL (`https://api.nano-gpt.com/api/v1legacy`) for clients that mishandle thinking output. Check current docs before using it.

**Balance errors:** top up, or confirm the key is allowed to bill from balance rather than subscription-only access.

## FAQ

**Do I need a subscription?** No. Pay-as-you-go from a prepaid balance; the optional Pro plan covers included open models only.

**Does streaming / tool calling work?** The vendor documents an OpenAI-compatible chat-completions endpoint with streaming and tools; support varies by model, so test your chosen model before depending on either.

**How does the 5% discount work?** Sign up through the referral link; eligible usage is discounted automatically, with some request types excluded by NanoGPT's terms.

**Is this affiliated?** Yes — disclosed at the top. The author earns 10% of eligible usage charges.

## Keep reading

- [what each model costs per 1,000 messages](14-nanogpt-cost-per-1000-messages.html)
- [same key in your editor](05-cheap-coding-api-cline.html)
- [using the key in a chat app](03-nanogpt-sillytavern-setup.html)
- [the budget model used above](08-deepseek-v41-flash-api-price.html)

**[Create a key and make your first call →](https://nano-gpt.com/r/TLETYCNX)**
