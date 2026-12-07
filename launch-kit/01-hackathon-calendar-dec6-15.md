# FairMark — Hackathon Social Calendar (Dec 6 – Dec 15, 2026)

Calibrated against live Dec 2026 X data (`@solana` $85M+ off-hours volume, $1.8B weekly spot tokenized equities, `@Backpack` $3.64B Nov share, `@xStocksFi` $547M TVL, `@coingecko_api` + `@solanamobile` + `@SuperteamEarn` Long Tail track, `@beeman_nl` Seeker Connect).

**Posting rules across all 10 days:**
- Best X windows: **14:30–16:30 UTC** (US pre-market / EU afternoon) OR **Sat/Sun 17:00 UTC** (peak Weekend Gap shock!).
- Always attribute `@coingecko_api` whenever showing live data, and clarify rankings/labels are computed by FairMark.
- Never include personal/real-name handles or domains—only `fairmark.chainsona.dev` and `[HUMAN: @X_HANDLE]`.

---

## Day 1 — Sun Dec 6 (Weekend Gap Shock Hook)
- **Channel:** X (Single Punchy Post + Promo Video) + Reels/TikTok/Shorts
- **Attach:** `launch-kit/video/fairmark-promo-1080p.mp4` (X widescreen) or `launch-kit/video/fairmark-promo-vertical-9x16.mp4` (Reels/Shorts/TikTok) — fallback static card: `design/brand/03-social-spread-proof.png`
- **Action:** Run `node scripts/generate-spread-post.mjs` to refresh live numbers if desired.

**Copy:**
```text
Wall Street is closed. Tokenized stocks on Solana aren't.

Right now on Solana, 4 separate issuers print an "NVDA" token.
Same company. Wildly different execution:

• #1 Liquid mint: +36.9 bps vs 69-venue global consensus
• Thin mint: +2,755 bps (+27.5% overpay)

On a $100 swap, picking the wrong mint costs $27.19 before slippage.

Building FairMark for @solanamobile Seeker so you see the real price before you tap swap.

Consensus & rankings computed by FairMark · Data by @coingecko_api
```

---

## Day 2 — Mon Dec 7 (Brand Reveal — Carbon Monolith)
- **Channel:** X (Visual Drop) + Solana Mobile Discord `#showcase`
- **Attach:** `design/brand/01-brandkit-master.png`

**Copy:**
```text
Most crypto trading apps look like slot machines.

If you're comparing 70+ global venues to avoid overpaying on tokenized stocks, the interface should feel like a precision instrument.

Introducing FairMark Carbon Monolith:
• OLED Void (#000000) + Carbon (#141417) + Stark White (#FFFFFF) + Acid Volt (#D4FF00)
• Calibrated F. Mark — circular Acid Volt dot anchors equilibrium
• Zero pill soup. Space Grotesk + JetBrains Mono. One clear verdict.

See the real price. Built for @solanamobile Seeker.
```

---

## Day 3 — Tue Dec 8 (Fake Open-Interest Trap Teardown)
- **Channel:** X (Short 3-Post Thread)
- **Attach:** Post 1 -> `docs/screenshots/seeker-nvda-consensus.png` | Post 2 -> `docs/screenshots/seeker-nvda-traps.png`

**Post 1/3:**
```text
Why raw average prices for tokenized stocks lie to you 🧵

When we pulled 75+ global NVDA perpetual venues via @coingecko_api, we found exchanges reporting $43M+ in 24h volume on top of $2,600 in actual open interest.

Here is how FairMark strips out fake liquidity before ranking Solana mints:
```

**Post 2/3:**
```text
Live example on $NVDA:
• Hotcoin Futures: $2,821 OI vs $43.66M vol -> EXCLUDED
• Bitrue Futures: $2,634 OI vs $43.11M vol -> EXCLUDED
• Storm Trade / GMX V2 Solana: <$560 OI -> EXCLUDED

FairMark computes an OI-weighted trimmed median across healthy venues and recomputes basis directly from (mark - index) / index.
```

**Post 3/3:**
```text
Then we rank every competing Solana SPL mint by slippage-adjusted edge, GT safety score, mint/freeze authority, and top-10 holder concentration.

No AI guesswork. Pure pre-trade math on your Seeker.

Built for the Long Tail hackathon with @coingecko_api, @solanamobile & @SuperteamEarn.
```

---

## Day 4 — Wed Dec 9 (Symbol Collision & Overpay Guardrail Demo)
- **Channel:** X (Short 20s Screen Recording or Screenshot)
- **Attach:** `[HUMAN: 15-sec clip tapping Securitize NVDA -> Overpay Guardrail -> 1-tap Switch to #1 NVDA]` (fallback: `docs/screenshots/seeker-nvda-execution.png`)

**Copy:**
```text
4 different issuers on Solana use the ticker "NVDA".
3 different issuers use "SPY".
4 different issuers use "AAPL".

Pick the wrong one on a thin pool and Jupiter quotes 100% price impact.

So we built a hard pre-trade guardrail into FairMark:
• Flags colliding tickers + Top-10 holder concentration
• Warns when a mint trades >100 bps over global consensus
• Gives a 1-tap "Switch to #1 Mint" button before Seed Vault signs

Data by @coingecko_api · Guardrails computed by FairMark.
```

---

## Day 5 — Thu Dec 10 (Seeker Native Hardware & OS Stack)
- **Channel:** X (Product Photography Drop + Tag `@beeman_nl`)
- **Attach:** `design/brand/04-social-seeker-stack.png`

**Copy:**
```text
A web dashboard wrapped in a WebView doesn't belong on a phone.

FairMark is built natively for @solanamobile Seeker:
• Seeker Connect + Seed Vault 1-tap Jupiter V0 swaps (shoutout @beeman_nl for the SDK)
• Native Android Home-Screen Widget (live NVDA / TSLA / XAU bps)
• Android Share Sheet + Text Selection: share any $NVDA tweet or raw SPL mint -> instant mint ranking
• .skr domain + SGT hardware pass with Privacy Mode

No API keys in the APK. Sub-second cold start on real Seeker hardware.
```

---

## Day 6 — Fri Dec 11 (Gold 1g vs 1oz Real-World Edge Case Story)
- **Channel:** X (Builder-in-Public Engineering Post)
- **Attach:** `docs/screenshots/seeker-markets.png`

**Copy:**
```text
Favorite real-world bug we caught testing FairMark live on Seeker this week:

On Solana, $VNXAU is 1 GRAM of gold (~$121).
Global gold consensus is 1 TROY OUNCE (~$3,765).

A naive price comparator saw "-9,685 bps" and crowned a 1-gram token "#1 Best Discount."

We shipped a unit-scale mismatch guard (>3,500 bps outlier exclusion) so $XAU cleanly ranks true 1-oz Solana mints ($XAUT0, $PAXG, $XAUM) and flags fractional scale mismatches automatically.

Shipping against real live markets beats mock JSON every time. Data by @coingecko_api.
```

---

## Day 7 — Sat Dec 12 (Live Weekend Spread Report #1 — Franchise Launch!)
- **Channel:** X (Live Data Drop — **Sat 17:00 UTC**)
- **Action:** Run `node scripts/generate-spread-post.mjs` and paste the fresh live table directly!
- **Attach:** `docs/screenshots/seeker-home.png` or `design/brand/03-social-spread-proof.png`

**Template (auto-filled by `scripts/generate-spread-post.mjs`):**
```text
Weekend Spread Report #1 — Wall St closed, Solana live 24/7.

Live cross-venue RWA snapshot via FairMark:
• $NVDA: [LIVE_MARK] ([LIVE_VENUES] venues) · Best SPL: [LIVE_BEST] ([LIVE_BPS])
• $TSLA: [LIVE_MARK] ([LIVE_VENUES] venues) · Best SPL: [LIVE_BEST] ([LIVE_BPS])
• $XAU:  [LIVE_MARK] ([LIVE_VENUES] venues) · Best SPL: [LIVE_BEST] ([LIVE_BPS])

Tokenized stocks on Solana just cleared $1.8B weekly spot volume. Checking consensus before swapping is no longer optional.

Computed by FairMark · Data by @coingecko_api
```

---

## Day 8 — Sun Dec 13 (Ecosystem Comparison — Execution Math vs Advice)
- **Channel:** X (Text-Only High-Contrast Post — great for quote-tweets/bookmarks)

**Copy:**
```text
Tokenized stocks on Solana now span @xStocksFi ($547M TVL), @Backpack Securities ($3.6B+ monthly vol), Ondo, Securitize, and PreStocks ($SPCX, $ANT).

Fragmentation is great for liquidity competition—terrible if you tap the wrong mint on mobile.

You don't need an AI chatbot guessing stock picks.
You need 3 seconds of verifiable pre-trade math:

1. Real 70-venue global consensus mark
2. Every Solana SPL mint ranked by net edge + pool depth + GT score + authorities
3. 1-tap Jupiter execution through Seeker Seed Vault

That's FairMark. Launching standalone APK Tuesday for the Long Tail hackathon.
```

---

## Day 9 — Mon Dec 14 (Pre-Launch Teaser + APK Release Prep)
- **Channel:** X + Solana Mobile Discord / Superteam Telegram
- **Attach:** `design/brand/02-og-launch-banner.png`

**Copy:**
```text
Tomorrow we ship FairMark v1.0.0 — standalone Android APK + public source-available repo for @solanamobile Seeker.

Everything tested end-to-end on real Seeker hardware:
✓ 69–100 live venues per RWA via @coingecko_api
✓ GT Score, mint/freeze authority & Top-10 concentration badges
✓ Live Jupiter route + You Pay / Est. Receive preview
✓ On-chain Consensus Proof Memo attestations (Mainnet & Devnet)
✓ Zero CoinGecko keys in the APK

Drop a reply if you have a Seeker and want the APK first thing tomorrow.
```

---

## Day 10 — Tue Dec 15 (OFFICIAL LAUNCH DAY MEGA-THREAD — Submit Before 23:59 UTC!)
- **Channel:** X (5-Post Pinned Launch Thread) + Superteam Earn + Discord + Telegram
- **Attach:**
  - Tweet 1: `launch-kit/video/fairmark-promo-1080p.mp4` (32s studio Carbon Monolith launch film — or your `[HUMAN: DEMO_VIDEO_URL]` <=2m45s Seeker walkthrough!)
  - Tweet 2: `design/brand/03-social-spread-proof.png`
  - Tweet 3: `docs/screenshots/seeker-nvda-execution.png` (or `docs/screenshots/seeker-home.png`)
  - Tweet 4: `design/brand/04-social-seeker-stack.png`
  - Tweet 5: `design/brand/02-og-launch-banner.png`

**Tweet 1/5 (Hero Video + Timestamps — proven high-bookmark format):**
```text
Introducing FairMark — pre-trade execution terminal for tokenized stocks on @solanamobile Seeker.

See the real price across 70+ venues, avoid +2,700 bps thin-mint traps, and execute verified Solana SPL swaps in 1 tap via Seed Vault.

Public source + live standalone APK 👇

0:00 Weekend Gap problem ($27.52 saved per $100)
0:30 Live 69-venue Consensus & Spread Ruler
1:05 Overpay Guardrail (100% impact blocked)
1:35 Android Share Sheet + Home Widget
2:05 Seed Vault execution & On-chain Proof

Built for Long Tail with @coingecko_api & @SuperteamEarn.
```

**Tweet 2/5 (Why It Exists):**
```text
Tokenized stocks on Solana just hit $1.8B weekly volume and $85M+ on holidays when Wall Street is closed.

But "NVDA on Solana" is 4 different SPL mints across competing issuers—with 4 issuers printing the identical ticker.

FairMark reconciles 34 RWA issuers & 70+ derivative venues into one OI-weighted trimmed-median mark and automatically strips fake-OI traps.
```

**Tweet 3/5 (Execution & Safety):**
```text
Before Seed Vault opens, FairMark shows you:
• Exact Jupiter route + You Pay -> Est. Receive
• Consensus delta in bps + real dollar savings vs worst mint
• GT Score, Mint/Freeze authority flags, & Top-10 holder concentration
• Automatic Overpay Guardrail (>100 bps) with 1-tap switch to #1 mint
• Optional on-chain Solana Memo Consensus Proof
```

**Tweet 4/5 (Built For Seeker Hardware):**
```text
Zero WebViews. Zero API keys bundled in the APK.

• Official Seeker Connect SDK + Seed Vault signing
• .skr domain & Token-2022 SGT hardware pass (with Privacy Mode)
• CoinGecko Solana Wallet API holdings & unrealized PnL
• Native Android Home Widget + ACTION_SEND Share Sheet (works with $NVDA or raw SPL mints!)
```

**Tweet 5/5 (Links & CTA):**
```text
Try FairMark on your Seeker today:

• Standalone APK: [HUMAN: APK_RELEASE_URL]
• Source Code (Source-Available): [HUMAN: GITHUB_REPO_URL]
• Live Proxy Health: https://fairmark.chainsona.dev/health
• Superteam Submission: [HUMAN: SUPERTEAM_SUBMISSION_URL]

Consensus marks, rankings & risk labels computed by FairMark · Data by @coingecko_api.

RT to save a Solana trader from a +2,700 bps weekend fill.
```
