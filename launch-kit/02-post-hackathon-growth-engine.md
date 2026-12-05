# FairMark — Post-Hackathon Growth Engine (Dec 16, 2026 – Jan 31, 2027 & Beyond)

Hackathon ends Dec 15. Tokenized stocks on Solana (`$1.8B/wk`, `2.2M` holders, `@solanamobile` + `@Ledger` Atom expanding dApp Store hardware) are just getting started. This playbook turns FairMark into a self-sustaining **3×/week media + distribution machine** with near-zero manual writing.

---

## Core Cadence (Repeatable Every Week)

| Slot | Franchise | Effort | Purpose |
|---|---|---|---|
| **Saturday 17:00 UTC** | **Weekend Spread Report #N** | 2 min (`node scripts/generate-spread-post.mjs`) | Own the "Wall St closed, Solana live" data niche; high bookmarks & RTs |
| **Tuesday 15:00 UTC** | **Issuer / Liquidity Deep Dive** | 10 min | Compare `@xStocksFi`, `@Backpack`, Ondo, PreStocks (`$SPCX`, `$ANT`) with live screenshots; attracts issuer RTs |
| **Thursday 16:00 UTC** | **Seeker Feature / Shipping Drop** | 10 min | dApp Store milestones, Ledger Atom readiness, new RWA listings, user feedback wins |

---

## 6-Week Post-Hackathon Campaign Roadmap

### Week 1 (Dec 16 – Dec 22): Hackathon Retro + dApp Store Submission
- **Wed Dec 16 — Post-Hackathon Ship Log:**
  ```text
  Just shipped FairMark for the @coingecko_api x @solanamobile Long Tail hackathon.

  5 real bugs we only caught by testing on a physical Seeker against live Analyst Pro markets:
  1. 1-gram gold ($VNXAU) vs 1-oz gold consensus looked like a "-96% discount"
  2. RN Modal + Jetpack Compose View crashed Android Dialog on TradeSheet
  3. Whale wallets with 100+ Token-2022 NFTs triggered N+1 RPC timeouts on SGT check
  4. Raw SPL mints in Android Share Sheet needed onchain metadata resolution
  5. Overpriced guardrail shouldn't show green savings vs an even worse mint

  Next stop: Solana dApp Store submission.
  ```
- **Sat Dec 19 — Weekend Spread Report #2:** Run `node scripts/generate-spread-post.mjs` + attach fresh Seeker screenshot.
- **Action (`[HUMAN]`):** Submit production-signed APK to `https://publish.solanamobile.com`.

### Week 2 (Dec 23 – Dec 29): Holiday Market Closure Spike (CHRISTMAS / BOXING DAY!)
- **HIGHEST VIRAL WINDOW OF THE YEAR:** Remember `@solana`'s Thanksgiving post (*"While Wall Street took Thursday off, tokenized stocks on Solana did $85M+"* -> 1.4K likes, 125K views)! Christmas Eve / Christmas Day (Dec 24–25) is an exact repeat—TradFi closed for 40+ hours while Solana trades nonstop!
- **Thu Dec 25 — Holiday Gap Live Special:**
  ```text
  Wall Street is closed for Christmas. Solana tokenized stocks aren't.

  Live FairMark dispersion check across 70+ global venues:
  [RUN: node scripts/generate-spread-post.mjs --holiday]

  If you're trading $NVDA, $TSLA, $SPCX, or $XAU onchain today, check the real consensus mark before swapping.

  Data by @coingecko_api · Rankings computed by FairMark.
  ```

### Week 3 (Dec 30 – Jan 5): Solana dApp Store Launch + Curator Outreach
- **Launch Post (once `[HUMAN: DAPP_STORE_URL]` goes live):**
  ```text
  FairMark is now live on the @solanamobile Seeker dApp Store.

  1-tap install. No sideloading.
  • 70+ venue Global Consensus Mark
  • Colliding-ticker & fake-OI trap filtering
  • GT Score + Mint/Freeze authority badges
  • 1-tap Seed Vault Jupiter swaps

  Install on Seeker: [HUMAN: DAPP_STORE_URL]
  Data by @coingecko_api.
  ```
- **Direct Curator Outreach (`[HUMAN]` — polite 2-line DM/reply, zero spam):**
  - **`@0xC00per`** (*Weekly Top 5 Seeker dApps*): `"Hey Cooper — just got FairMark live on the Seeker dApp Store. Ranks competing Solana tokenized stock mints (NVDA, TSLA, AAPL, XAU) vs 70-venue global consensus w/ native Home Widget + Share Sheet + Seed Vault swaps. Happy to share a 30s clip if it fits an upcoming Top 5!"`
  - **`@marinonchain`**: Share Seeker `.skr` + SGT Hardware Pass screenshot + live stats.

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
- **Thu Jan 15 — Hardware Narrative Post:**
  ```text
  With @solanamobile bringing the Solana dApp Store to @Ledger Atom, hardware-signed mobile DeFi is going mainstream.

  Every swap in FairMark already verifies the exact SPL mint address, flags mint/freeze authorities, and stamps optional on-chain Consensus Proofs via Solana Memo before your Secure Element / Seed Vault signs.

  Pre-trade truth belongs inside the hardware wallet flow.
  ```

### Week 6 (Jan 20 – Jan 31): Open Data API / Community Feedback Loop
- **Poll + Feature Roadmap Post:**
  ```text
  Seeker traders — what should FairMark v1.2 ship next?

  1. Push notifications when best Solana mint drops < 0 bps vs consensus
  2. Limit orders via Jupiter Trigger directly from the Spread Ruler
  3. Multi-asset portfolio spread P&L tracker (Cost basis vs Global Mark)
  4. Native Wear OS / Lock-screen spread ticker

  Reply with 1–4. Highest demand ships next week.
  ```

---

## Evergreen Reply & Quote-Tweet Playbook

Whenever `@solana`, `@SolanaFloor`, `@xStocksFi`, `@Backpack`, `@JupiterExchange`, or `@orca_so` posts about tokenized stock volume or weekend trading, reply within 30 minutes with ONE live data screenshot from FairMark + 2 lines:
```text
Wild seeing [ASSET] volume spike while Wall St is closed—right now FairMark tracks [N] healthy venues at [MARK] with a [SPREAD]% dispersion across Solana mints. Best liquid SPL mint is [BEST_MINT] ([BPS]).

Data by @coingecko_api
```
*(No hard sell, no link spam—people click your profile when the data screenshot is cleaner than anything else in the thread.)*
