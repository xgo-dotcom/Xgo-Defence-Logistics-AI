# Xgo Defence Logistics AI Starter — US$99

**Version: 1.3.2**  •  **Price: US$99 subscription**  •  Works offline, no account needed

## What's new in v1.3.0 (Dec 2026)

- Fixed: a training session missing `attendees` no longer crashes the plan (it now defaults to 0, and bad values give a clear error instead).
- New: `--report [file]` writes a realistic tabbed HTML plan (Plan / Equipment / Deliveries / Help & Privacy).
- New: plan date is now set in config (`demo_date`) instead of hard-coded in code, so the sample plan stays reproducible.
- Visible wording is now realistic with no DEMO banner; the full honest limits stay in this README, SAFETY.md, and PRIVACY.md.

## Settings, help, privacy & offline mode

- **Settings:** in-app Settings screen (HTML products) or `config.example.json` / `--settings` (Python products). Change names, defaults, and limits there — no code editing needed for everyday changes.
- **Help:** in-app Help screen, plus this README. Every screen and button is labelled in plain English.
- **Privacy:** see `PRIVACY.md` in this pack. Works offline, no account, no tracking, nothing sent anywhere.
- **Offline mode:** the built-in features run on your own device with no internet connection and no API key. A live connection, if you want one later, needs your own account/API key — see the Honest limits section below.


A simple, **non-weapon, non-combat** administrative support tool for
defence logistics and training planning. Demo / educational only.

## What it does

- Loads training, equipment and supply data from a JSON file
- Lists training sessions, sorted by date and time
- Flags **scheduling conflicts** — same time and same location
- Tracks equipment maintenance dates and flags **overdue** and **due-soon** items
- Lists planned supply deliveries by date
- Runs offline, standard-library Python only, no network access

## What it does NOT do

- **No weapons, no targeting, no surveillance, no intelligence, no combat operations.**
- No autonomous decisions — **human-in-the-loop only**. A person must review
  every plan before acting.
- No classified data, no real defence systems, no real people or units.
  All included data is made-up sample data.
- Not for operational military use. Any real defence work needs proper
  authorisation, clearance and professional review.
- No guarantee of accuracy or suitability. See SAFETY.md.

## Setup — 5 steps

1. Make sure Python 3 is installed: `python3 --version`
2. Download / unzip this kit
3. Open a terminal in the kit folder
4. Run the demo: `python3 logistics.py --demo`
5. To use your own data, copy `sample_data.json`, edit it in the same
   format, and run: `python3 logistics.py your-data.json`

## Files

| File | What it is |
|---|---|
| `logistics.py` | The tool — Python, standard library only |
| `sample_data.json` | 5 sample training sessions, 3 equipment items, 2 supply deliveries — all made up |
| `README.md` | This file |
| `SAFETY.md` | Safety and scope statement — read it first |
| `config.example.json` | Example settings, no real keys |

Also included in this package: `.editorconfig` · `.gitattributes` · `.github` · `.gitignore` · `BRANCH-PROTECTION.md` · `CHANGELOG.md` · `CODEOWNERS` · `CODE_OF_CONDUCT.md` · `CONTRIBUTING.md` · `GEMINI.md` · `LICENSE` · `PRIVACY.md` · `SECURITY.md` · `SUPPORT.md` · `test.js` — support, privacy, security, licence and GitHub permission files where shown. Ask first / pull request only / only moelzy merges; never send passwords, card details or codes.

## Try it — example output

```bash
python3 logistics.py --demo
python3 logistics.py --help
```

```
-- Training sessions (5) --
  2026-12-14 09:00  TRN-001  Basic First Aid Refresher — Training Hall A (12 attendees)
-- Scheduling conflicts --
  ! CONFLICT: TRN-002 'Logistics Planning Workshop' clashes with TRN-001 at Training Hall A on 2026-12-14 at 09:00
  ! OVERDUE: EQ-001 Sample Forklift A — maintenance was due 2026-12-01
```

A missing file, bad JSON, a missing field, or a bad date gives a clear
`Error:` message and exit code 1 — not a crash. The maintenance
warning window (default 14 days) now comes from `config.json` /
`config.example.json` instead of being hard-coded.

## Price

**US$99 subscription** — by Joel Garland / Xgo AI.

## Limits

Demo / educational only. Do not enter real, sensitive or classified data.
Do not use it to make operational decisions without human review and
proper authorisation.

## Speed — quicker response time

- **Demo mode is instant.** This tool runs offline on your own computer — no network, no account, no API key, and no artificial delays. A demo scan runs in well under a second.
- **Live speed, where it applies, depends on the buyer's computer, model, and endpoint** — not on Xgo. Small local models are faster; large models are slower.
- Speed here means the demo is instant and there is nothing to wait for — not a claim to be faster than ChatGPT, Grok, or any big platform.

## How Xgo compares with the big platforms — honestly

- **Simple:** single-file or standard-library code a buyer can read, edit, and run on their own computer. No hidden service, no black box, no 100-file install.
- **Offline demo, subscription only:** the demo runs with no account, no API key, and no internet connection. Subscription only — no one-off purchase and no per-message bill from Xgo; cancel any time through Stripe (or PayPal once live).
- **Yours to keep:** the files are the buyer's to run and change. No account to be locked out of, no platform change that takes a feature away overnight.
- **Honest limits, in writing:** every pack says what it does not do.

We do **not** claim to outperform Grok / xAI, OpenAI, or any big platform on capability, speed, or scale. They are far bigger systems, built by far bigger teams. Xgo wins on being small, simple, readable, cheap, and yours.

## Google Gemini (1.3.2)

**What Gemini can do:** Google's Gemini models (for example `gemini-3.8-flash`) understand text and images, handle long documents, and answer fast through the Gemini API. You use your own API key from Google AI Studio — see `GEMINI.md` for the exact endpoint, model, and setup.

**Gemini 3 models (Dec 2026):** default `gemini-3.8-flash` — 1,048,576-token context, up to 64,000 tokens of output, multimodal text/image/audio/video input, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026. Pro option `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers. Gemini 3 Flash Preview — $0.50/$3.00, 1M context.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

**What this product does with it:** Optional upgrade: ask Gemini to turn a generated plan into a plain-language summary for a training debrief. Only ever use the made-up sample data — never real operational, personnel, or classified information. The planner itself stays local and offline.

**Honest limits:** This product does not beat Gemini on raw capability, model size, or scale — Gemini is Google's model, and this starter simply gives you a simple way to use it. Gemini needs internet, your own key, and Google's usage terms (which may include charges). The product still works fully offline without Gemini. Gemini can get things wrong, so check its answers before acting on them. What Xgo offers instead is honest and simple: a subscription price, subscription only, no account needed, and a starter made to help people.

## Future-proofing (v1.3.2 — Dec 2026)

- **Version:** 1.3.2.
- **New in 1.3.2:** Gemini 3 models — default `gemini-3.8-flash`, pro option `gemini-3-pro` — see `GEMINI.md`; version bump only, no price change. Python tools print it with `--version`; HTML products carry it in this README and in a comment at the top of the file.
- **How to run it:** python3 logistics.py (uses the included demo data). Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files in this folder, re-run the demo / checks above, then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** There is no external API here: it reads local demo data only. Nothing a platform changes can break it — just re-run it after a Python upgrade.
- **No API keys included:** No key, token, password or account is included in this product. Any live connection needs the buyer's own key/token, kept in an environment variable or in their own config file — never in the code, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform, a model provider or a browser changes. That is the part to re-test first.


## New specifications v1000.0 (28 Dec 2026)
- Local/offline-first and privacy where relevant; honest demo/starter limits — no fake live, real-money, carrier, military or audited claims.
- How to use: follow this README's setup steps on your own machine; keep credentials in your own config, never commit secrets.
- Guide picture (`guide.png`) and promo video (`promo.mp4`) live in the GitHub package where published.
- © Joel Garland / Xgo — All Rights Reserved. Ask first before coding: open an issue, pull request only, at least 1 approval, moelzy merges.

## 👑 Subscribe — A$20/month (Stripe or PayPal, subscription only)

- **Subscribe with Stripe — A$20/month:** live now — [subscribe safely on Stripe](https://buy.stripe.com/7sY14nbvdgUp8IebJM33W00) (pay only on Stripe checkout).
- **Subscribe with PayPal — A$20/month:** checkout being set up by the owner (not live yet, no payment taken here).
- Subscription only — no one-off purchase. Software package + app included; cancel any time with Stripe (or PayPal once live).
- Pay only on Stripe or PayPal checkout — never by bank transfer, gift card or code. No card details are entered in this app.
- PayPal subscription checkout is still being set up by the owner; the Stripe link above is the live checkout. Owner bank/tax setup stays inside Stripe/PayPal only — never in chat or this repo.


## Support

See `SUPPORT.md` for how to get help, the honest demo/starter limits, and the permission-only contribution rules (ask first, pull request only, only moelzy merges).


## Package picture

Xgo Defence Logistics AI uses the Xgo realistic professional v4 picture (deep navy/gold, adult presentation, no cartoon/kid look), embedded as the hero/guide picture in `the package picture pack`. Image: AI-generated realistic picture — not a photograph. Honest limits: Visible wording is now realistic with no DEMO banner; the full honest limits stay in this README,….
