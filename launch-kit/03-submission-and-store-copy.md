# FairMark — Superteam Submission, Solana dApp Store & GitHub Release Copy

Replace `[HUMAN: ...]` placeholders using `launch-kit/HUMAN-RUNBOOK.md` before submitting.

---

## 1. Superteam Earn Hackathon Submission (`Long Tail: Seeker Mobile Apps with Coingecko Data`)

### Project Title
`FairMark — Pre-Trade Execution Intelligence for Tokenized Stocks on Solana Seeker`

### One-Line Tagline
`See the real price. Compare competing Solana RWA mints against 70+ global venues and swap in 1 tap via Seeker Seed Vault.`

### Short Description (<= 280 chars)
`FairMark reconciles 34 RWA issuers and 70+ global derivative venues into an OI-weighted Global Consensus Mark, flags fake-OI traps & colliding tickers, surfaces GT security/authority badges, and executes verified Solana SPL swaps in 1 tap via Seeker Seed Vault. Data by CoinGecko API.`

### Full Submission Description
```markdown
## The Problem
Tokenized stocks on Solana now exceed $1.8B in weekly spot volume, yet "NVIDIA on Solana" is not one token. Across CoinGecko's live RWA registry, NVDA spans 14 global tokens and 4 competing Solana SPL mints—with 4 separate issuers printing the identical ticker `NVDA`. During off-hours and weekend gaps (when Wall Street is closed), simultaneous quotes diverge sharply: thin Solana mints can trade +2,740 bps (+27.4%) above global consensus or carry 100% Jupiter price impact, while low-OI venues report $43M+ in 24h volume atop $2,600 of real open interest.

## What FairMark Does
FairMark is a native Solana Seeker pre-trade execution terminal ("See the real price.") that turns cross-venue CoinGecko microstructure data into a 3-second mobile decision:

1. **Global Consensus Mark & Fake-OI Trap Filter:** Aggregates up to 70+ perpetual venues per underlying, computes an OI-weighted trimmed median, recomputes basis directly from `(mark - index) / index`, and automatically excludes fake-OI wash venues (`Hotcoin`, `Bitrue`, `Storm Trade`, `GMX V2 Solana`).
2. **Slippage-Adjusted Solana Mint Ranking & Unit-Scale Guard:** Ranks every competing Solana SPL mint by net edge, pool liquidity depth, and real dollar savings per $100—automatically flagging colliding ticker symbols and unit-scale mismatches (e.g., 1-gram `VNXAU` vs 1-oz Gold `XAUT0`).
3. **On-Chain Token Safety & Overpay Guardrail:** Surfaces CoinGecko onchain `GT Score`, `Mint Authority`, `Freeze Authority`, holder count, and `Top 10 >= 80%` concentration warnings directly on each mint card and inside the TradeSheet. Selecting any thin/overpriced mint (>100 bps) triggers an Overpay Guardrail with a 1-tap "Switch to #1 Mint" rescue button.
4. **Native Solana Seeker Execution & OS Integrations:**
   - **Seeker Connect + Seed Vault:** Official `@solana-mobile/seeker-connect-react-native` MWA signing for live Mainnet Jupiter V0 swaps (`You Pay -> Est. Receive`) and Mainnet/Devnet on-chain Consensus Proof Memo attestations (`@solana-program/memo`).
   - **Native Android Home-Screen Widget (`FairMarkWidgetProvider.kt`):** Pins live NVDA / TSLA / XAU consensus vs best Solana mint bps right on the Seeker home screen.
   - **Android Share Sheet (`ACTION_SEND`) & Text Selection (`ACTION_PROCESS_TEXT`):** Share any X post (`$NVDA`) or raw Solana SPL mint address (`Xsc9qv...9qEh`) from anywhere on Android to launch `fairmark://resolve`.
   - **`.skr` Domain & SGT Hardware Pass + Wallet PnL:** Resolves `.skr` identity, verifies Token-2022 Seeker Genesis Token (SGT) ownership via batched RPC, and displays Solana holdings + unrealized PnL + token logos with Privacy Mode masking.

## How CoinGecko API Is Used
All CoinGecko API requests run exclusively through our isolated Hono proxy (`https://fairmark.trade`, non-root Node 22 container behind Cloudflare Edge TLS) with TTL + stale-while-revalidate caching. **Zero API keys ship inside the Android APK or repository.**
- `GET /rwas/markets` & `GET /rwas/list` — Live catalog & Share Sheet resolution
- `GET /rwas/{id}?tokens=true&tokenized_market_data=true&perps_market_data=true` — Multi-issuer Solana SPL census & colliding-symbol detection
- `GET /derivatives?rwa_ids={id}&contract_type=perpetual&order=open_interest_desc` — Multi-venue consensus mark & fake-OI trap exclusion
- `GET /rwas/{id}/market_chart` — 7-day trend sparklines
- `GET /onchain/simple/networks/solana/token_price/{addresses}` & `/onchain/networks/solana/tokens/{address}/pools` — Live per-mint DEX prices & pool depth
- `GET /onchain/networks/solana/tokens/{address}/info` — `gt_score`, `mint_authority`, `freeze_authority`, `holders.count`, `top_10`, and SPL mint metadata resolution
- `GET /onchain/wallets/{address}/balances?networks=solana`, `/pnl?networks=solana`, & `/onchain/networks/solana/tokens/multi/{addresses}` — Connected Seeker portfolio, unrealized PnL, and batch logos

*Attribution & Compliance:* `Data by Coingecko API` is attributed on every data-bearing screen and widget, and FairMark explicitly discloses in-app that consensus marks, rankings, savings, and risk labels are computed by FairMark (not CoinGecko fields).

## Why This Is Not a Starter Recipe Reskin
Unlike the static browser `rwa-analytics` recipe, FairMark is a native Seeker execution app featuring an OI-weighted trimmed-median consensus engine, basis recomputation, fake-OI trap filtering, unit-scale mismatch protection, colliding-ticker guardrails, live Jupiter V0 Seed Vault swaps, Solana Memo attestations, Android Home Widget, Share Sheet raw-mint resolution, and `.skr`/SGT hardware verification.

## Links
- GitHub Repository: https://github.com/fairmarktrade/fairmark
- Installable Seeker APK: https://github.com/fairmarktrade/fairmark/releases/tag/v1.0.0
- Physical Seeker Walkthrough Video (<=3 min): https://youtu.be/pvWQ-ZTdhus
- Live Proxy Health Check: https://fairmark.trade/health
```

---

## 2. Solana dApp Store Listing Pack (`publish.solanamobile.com`)

- **App Name:** `FairMark`
- **Subtitle / Short Description (74 chars):** `Compare Solana tokenized stock mints vs 70+ global venues. Swap via Seed Vault.`
- **Category:** `DeFi` / `Finance`
- **Keywords:** `solana, tokenized stocks, rwa, nvda, tsla, jupiter, coingecko, seeker, spread, execution`
- **Support Email:** `[HUMAN: SUPPORT_EMAIL]`
- **Website:** `https://fairmark.trade`
- **Privacy Policy:** `https://fairmark.trade/privacy`
- **Terms of Use:** `https://fairmark.trade/terms`
- **Long Description:**
  ```text
  See the real price before you swap tokenized stocks on Solana.

  "NVDA" or "GOLD" on Solana can mean 4+ competing SPL mints from different issuers—often trading hundreds or thousands of basis points apart during off-hours and weekend gaps.

  FairMark aggregates 70+ global venues via CoinGecko API into one OI-weighted Global Consensus Mark, strips fake open-interest traps, and ranks every Solana SPL mint by real slippage-adjusted edge.

  KEY FEATURES
  • Global Consensus Mark & Spread Ruler: Visually see where every Solana mint sits relative to global consensus.
  • Overpay Guardrail: Flags colliding tickers, 1g/1oz unit-scale mismatches, and thin mints (>100 bps) with a 1-tap switch to the #1 liquid mint.
  • On-Chain Token Safety: Inspect GT Score, Mint/Freeze Authority status, holder count, and Top-10 concentration before signing.
  • 1-Tap Seed Vault Execution: Preview Jupiter routes and Est. Receive, then sign cleanly with Seeker Seed Vault.
  • Built for Seeker OS: Native Home-Screen Widget, Android Share Sheet ($NVDA or raw SPL mint), .skr domain & SGT hardware pass with Privacy Mode, and on-chain Solana Memo proofs.

  Data by Coingecko API. Consensus marks, mint rankings, and risk labels are computed by FairMark. Non-custodial; not financial advice.
  ```

---

## 3. GitHub Release `v1.0.0` Notes (also saved as `launch-kit/release-notes-v1.0.0.md`)

```markdown
## FairMark v1.0.0 — Solana Seeker Release

**See the real price.** Pre-trade execution intelligence for tokenized stocks on Solana Seeker.

### Highlights
- **Global Consensus Engine (`https://fairmark.trade`):** OI-weighted trimmed median across 69–100 live venues per RWA, recomputed `(mark - index) / index` basis, fake-OI trap exclusion, and 1g/1oz unit-scale mismatch protection.
- **Solana Mint Ranking & Safety:** Slippage-adjusted ranking, colliding-ticker alerts, CoinGecko onchain `GT Score`, `Mint/Freeze Authority` flags, Top-10 concentration badges, and hyper-clear relative liquidity depth bars.
- **1-Tap Seeker Execution:** Live Jupiter V0 quotes (`You Pay -> Est. Receive`), Overpay Guardrail (`>100 bps`), Seed Vault signing via `@solana-mobile/seeker-connect-react-native`, and Mainnet/Devnet Solana Memo Consensus Proofs.
- **Native Android OS Integrations:** Home-Screen Widget (`FairMarkWidgetProvider`), Android Share Sheet (`ACTION_SEND`) & Text Selection (`ACTION_PROCESS_TEXT`) resolving both `$TICKER` and raw SPL mints, plus `.skr` & SGT Hardware Pass with Privacy Mode.

### Install on Solana Seeker
1. Download `fairmark-v1.0.0-seeker.apk` below.
2. Install via Seeker file manager or `adb install -r fairmark-v1.0.0-seeker.apk`.
3. Zero configuration required—defaults to our live Analyst Pro proxy at `https://fairmark.trade` (override anytime under **Seeker -> Network & Advanced**).

*Data by Coingecko API · Consensus marks, rankings, and risk labels are computed by FairMark.*
```
