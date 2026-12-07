# FairMark — Post-Hackathon Growth Engine (Dec 16, 2026 – Jan 31, 2027)

Hackathon ends Dec 15, and **FairMark `v1.0.0` is already submitted to the Solana dApp Store** (Mainnet Release NFT [`3FqwbHkyQG7ch73VscgLhAe5HemwKTH2YbjnDdJ1VRW7`](https://solscan.io/token/3FqwbHkyQG7ch73VscgLhAe5HemwKTH2YbjnDdJ1VRW7)). This playbook turns FairMark into a low-effort **3×/week data + product media engine** powered by `scripts/generate-spread-post.mjs`.

---

## Core Weekly Cadence

| Slot | Franchise | Effort | Visual Asset | Goal |
| --- | --- | --- | --- | --- |
| **Saturday `17:00 UTC`** | **Weekend Spread Report #N** | 2 min (`node scripts/generate-spread-post.mjs`) | `launch-kit/social-assets/01-showcase-bento.png` or fresh Seeker capture | Own the "Wall St closed, Solana live" data niche (saves & RTs) |
| **Tuesday `15:00 UTC`** | **Issuer / Liquidity Deep Dive** | 10 min | `launch-kit/social-assets/03-fairmark-vs-jupiter-card.png` or live mint shot | Compare `@xStocksFi`, `@Backpack`, Ondo, PreStocks (`$SPCX`, `$ANT`) |
| **Thursday `16:00 UTC`** | **Seeker Shipping / Edge-Case Drop** | 10 min | `launch-kit/social-assets/06-seeker-native-stack-card.png` | dApp Store approval, Ledger Atom readiness, real market fixes |

---

## 6-Week Post-Hackathon Roadmap

### Week 1 (Dec 16 – Dec 22): Hackathon Retro + dApp Store Approval Watch
- **Wed Dec 16 — Post-Hackathon Ship Log** *(attach `launch-kit/social-assets/05-gold-1g-vs-1oz-card.png`)*:
  ```text
  Just wrapped FairMark v1.0.0 for the @coingecko_api x @solanamobile Long Tail hackathon.

  5 real bugs we only caught testing on a physical Seeker against live Analyst Pro markets:
  1. 1-gram gold ($VNXAU) vs 1-oz consensus looked like a "-96% discount"
  2. RN Modal + Jetpack Compose View crashed Android Dialog on TradeSheet
  3. Primary .skr reverse lookup returns null unless explicitly set -> added getSkrDomains fallback
  4. Whale wallets with 100+ Token-2022 NFTs triggered N+1 RPC timeouts on SGT check
  5. Overpriced guardrail shouldn't show green savings vs an even worse mint

  v1.0.0 is already in Solana dApp Store review (NFT 3Fqwb...VRW7).
  ```
- **Sat Dec 19 — Weekend Spread Report #2:** Run `node scripts/generate-spread-post.mjs` + attach fresh Seeker capture.

### Week 2 (Dec 23 – Dec 29): Christmas Holiday Market Closure Spike (PEAK WINDOW)
- **Why it matters:** Wall Street closes early Dec 24 and stays closed Dec 25 (40+ hours straight) while Solana tokenized stocks trade 24/7 — exact repeat of the Thanksgiving `$85M+` volume spike.
- **Thu Dec 25 (`16:00 UTC`) — Holiday Gap Live Special** *(attach `design/brand/03-social-spread-proof.png`)*:
  ```text
  Wall Street is closed for Christmas. Solana tokenized stocks aren't.

  Live FairMark dispersion check across 69+ global venues:
  [RUN: node scripts/generate-spread-post.mjs --holiday]

  If you're trading $NVDA, $TSLA, $SPCX, or $XAU onchain today, check the real consensus mark before swapping.

  Data by @coingecko_api · Rankings computed by FairMark.
  ```

### Week 3 (Dec 30 – Jan 5): Solana dApp Store Live + Curator Outreach
- **Launch Post (once `[HUMAN: DAPP_STORE_URL]` is approved)** *(attach `publishing/assets/feature-1200x1200.png` or `launch-kit/video/fairmark-promo-v3-square-1x1.mp4`)*:
  ```text
  FairMark is now live on the @solanamobile Seeker dApp Store.

  1-tap install. No sideloading.
  • 69+ venue OI-weighted Global Consensus Mark
  • Fake-OI trap filter & colliding-ticker guardrails
  • GT Score + Mint/Freeze authority badges
  • 1-tap Seed Vault Jupiter V0 swaps

  Install on Seeker: [HUMAN: DAPP_STORE_URL]
  Data by @coingecko_api.
  ```
- **Direct Curator Outreach (polite 2-line reply/DM, zero spam):**
  - **`@0xC00per`** (*Weekly Top 5 Seeker dApps*): `"Hey Cooper — FairMark just went live on the Seeker dApp Store. Ranks competing Solana tokenized stock mints (NVDA, TSLA, AAPL, XAU) vs 69+ CoinGecko venues with native Home Widget + Share Sheet + Seed Vault swaps. Happy to share a 28s clip if it fits an upcoming Top 5!"`
  - **`@marinonchain`**: Share clean `.skr` + SGT + Anchor PDA staked SKR integration highlight.

### Week 4 (Jan 6 – Jan 12): Pre-IPO & Issuer Showdown (`$SPCX`, `$ANT`, `$OPENAI`)
- **Tue Jan 7 — Pre-IPO Spotlight:**
  ```text
  You can already track $SPCX (SpaceX), $ANT (Anthropic), and $OPENAI (Pre-IPO) right alongside $NVDA and $TSLA inside FairMark.

  Where pre-IPO tokenized stocks diverge widest: thin pools + weekend volatility.

  FairMark shows live spread, pool depth, and Top-10 holder concentration in one tap on Seeker.

  Data by @coingecko_api · Computed by FairMark.
  ```
- **Tag-ins:** `@PreStocks`, `@sunrise`, `@Backpack`, `@xStocksFi`, `@JupiterExchange`.

### Week 5 (Jan 13 – Jan 19): Hardware Expansion Tailwind (Seeker + Ledger Atom)
- **Thu Jan 15 — Hardware Narrative Post** *(attach `design/brand/04-social-seeker-stack.png`)*:
  ```text
  With @solanamobile expanding the Solana dApp Store to @Ledger Atom, hardware-signed mobile DeFi is going mainstream.

  Every swap in FairMark already verifies the exact SPL mint address, flags mint/freeze authorities, and stamps optional on-chain Consensus Proofs via Solana Memo before Seed Vault signs.

  Pre-trade truth belongs inside the hardware wallet flow.
  ```

### Week 6 (Jan 20 – Jan 31): Community Feature Roadmap Poll
- **Thu Jan 22 — Poll:**
  ```text
  Seeker traders — what should FairMark v1.2 ship next?

  1. Push alerts when best Solana mint drops < 0 bps vs consensus
  2. Limit orders via Jupiter Trigger from the Spread Ruler
  3. Multi-asset portfolio spread P&L tracker (Cost basis vs Global Mark)
  4. Native Wear OS / Lock-screen spread ticker

  Reply with 1–4. Highest demand ships next.
  ```

---

## Evergreen Reply & Quote-Tweet Playbook

Whenever `@solana`, `@SolanaFloor`, `@xStocksFi`, `@Backpack`, `@JupiterExchange`, `@KobeissiLetter`, or `@orca_so` posts about tokenized stocks or off-hours volume, reply within 30 minutes with ONE live data screenshot + 2 lines:

```text
Wild seeing $[ASSET] volume spike while Wall St is closed — right now FairMark tracks [N] healthy venues at [MARK] with a [SPREAD]% dispersion across Solana mints. Best liquid SPL mint is [BEST_MINT] ([BPS]).

Data by @coingecko_api
```
*(No link spam — crisp data proof earns profile clicks and bookmarks naturally.)*
