# FairMark — <=2m 45s Physical Seeker Walkthrough Video Script

Designed for **both** the Superteam Earn judge review AND your Launch Day X Video (timestamped chapters match the highest-bookmark Solana Seeker demo format).

- **Target duration:** `2:35 – 2:45` (strictly under 3:00 cap)
- **Setup before hitting Record:**
  1. Ensure Seeker Wi-Fi is healthy (no `!` icon) and FairMark `v1.0.0` is installed with the new **Calibrated F-Mark** icon visible on the home screen alongside the **FairMark Home Widget**.
  2. Have your Seeker Seed Vault wallet ready (either Mainnet w/ small USDC/SOL or Devnet for zero-cost Memo proof).
  3. Start recording via ADB:
     ```bash
     adb -s SM02E4060322950 shell screenrecord --bit-rate 12000000 --time-limit 175 /sdcard/fairmark-demo.mp4
     ```

---

## Shot-by-Shot Script

### `0:00 – 0:25` · Hook, Native Home Widget & Dynamic Home Cockpit
- **Screen Action:** Start on Seeker Home Screen showing the Carbon Monolith **FairMark `F.`** icon and **FairMark Home Widget** (live `NVDA`, `TSLA`, `XAU` consensus vs best mint bps). Tap the FairMark icon (sub-second cold launch straight into the live **Home Cockpit**: scrolling spread tape, live Solana portfolio, Spotlight Card with smooth 7D Acid Volt curve and `Reconcile & Swap →`, and `Widest Gaps | Top Movers | Watchlist`).
- **Voiceover:**
  > "Tokenized stocks on Solana just crossed $1.8 billion in weekly volume—and $85 million on holidays when Wall Street is closed. The problem? 'NVDA on Solana' isn't one token—it's four competing SPL mints that can diverge by over 27 percent. This is FairMark, built natively for Solana Seeker so you see the real price before you tap swap."

### `0:25 – 0:55` · Live Spotlight, Markets & NVDA Consensus
- **Screen Action:** Tap `NVDA` on the Home Spotlight ticker strip (or switch to **Markets** underline tabs `All | Stocks | ETFs | Commodities` + `Vol ▾` sort), then tap **`Reconcile & Swap →`** into **`NVDA · FairMark`**.
- **Voiceover:**
  > "On Home and Markets, FairMark tracks 80 tokenized stocks, ETFs, and commodities powered by CoinGecko API through our server-side proxy—zero API keys inside the APK. Tap NVDA: our engine reconciles 69 healthy global derivative venues into an OI-weighted Global Consensus Mark, shows the 4-metric KPI strip, and plots every Solana mint on our Spread Ruler."

### `0:55 – 1:30` · Ranked Mints, Safety Badges & Fake-OI Traps
- **Screen Action:** Tap `SYMBOL COLLISION` banner to expand all 4 issuers using `"nvda"`. Show `#1 NVDA` (`Saves $27.52 per $100`, `GT 57`, relative pool depth bar) and `#2 NVDAX` (`GT 79`, `Freeze Auth`, `Mint Auth`, `235K holders`). Scroll down to **`Traps Excluded (6)`**.
- **Voiceover:**
  > "Four separate issuers print the ticker NVDA. FairMark ranks every Solana mint by slippage-adjusted edge, surfaces CoinGecko onchain GT scores, mint and freeze authorities, and Top-10 holder concentration. Scroll down: FairMark automatically excludes fake-OI wash venues reporting $43 million in volume on $2,800 of open interest."

### `1:30 – 2:00` · Overpay Guardrail & Live Jupiter TradeSheet
- **Screen Action:** Tap **`#4 NVDAON` (Ondo `+2,755 bps`)** -> notice sticky dock turns amber **`Review Risk`** -> tap **`Review Risk`** -> show red **`OVERPRICED / THIN MINT GUARDRAIL`** -> tap Acid Volt **`Switch to #1 NVDAX`** -> show live **You Pay `$50` -> Est. Receive `≈ 0.373 NVDAX`**, Jupiter route, `0.01%` impact, `GT 79`, `+$13.75` savings, and stark pure-white **`Confirm $50 → NVDAX`** CTA.
- **Voiceover:**
  > "Watch what happens if a trader taps an illiquid mint: FairMark triggers the Overpay Guardrail, shows 100% price impact, and gives a one-tap switch back to the #1 liquid mint. Now you see your live Jupiter route, exact estimated share output, token safety, and $13.76 saved on a $50 trade."

### `2:00 – 2:25` · Android Share Sheet Raw-Mint Resolution
- **Screen Action:** Switch to Notes / X / Chrome (or run `adb` Share intent during rehearsal) -> highlight/share `$TSLA` or raw Solana mint `Xsc9qvGR1efVDFGLrVsmkzv3qi45LTBjeUKSPmx9qEh` -> pick **FairMark** in Android Share Sheet -> lands directly on ranked Solana mints!
- **Voiceover:**
  > "And because FairMark is phone-native, you can share any cashtag or raw Solana mint address from X or Telegram straight into FairMark's Android Share Sheet to resolve and rank mints instantly."

### `2:25 – 2:45` · Seeker Pass, Seed Vault Execution & Close
- **Screen Action:** Tap **Seeker** tab -> tap **`Connect with Seeker`** -> approve Seed Vault -> show `.skr` / SGT badge + Privacy Mode toggle (`Hide` -> `••••••`) -> stamp an On-Chain Consensus Proof Memo (or execute live Mainnet swap) -> show Solana Explorer confirmation link!
- **Voiceover:**
  > "Connect in one tap with Seeker Connect and Seed Vault, toggle Privacy Mode on your holdings and CoinGecko Wallet PnL, and stamp an immutable Consensus Proof on Solana or swap straight into the verified mint. FairMark: see the real price. Built for Seeker and ready to install."

---

## Post-Recording Checklist (`[HUMAN]`)
1. Pull video: `adb -s SM02E4060322950 pull /sdcard/fairmark-demo.mp4 ~/Desktop/fairmark-demo.mp4`
2. Trim start/end dead air (keep strictly `< 2:55`).
3. Upload natively to X (for Day 10 Launch Thread) + YouTube Unlisted / Loom (for Superteam Earn form).
4. Paste URL into `README.md` line 136 and `[HUMAN: DEMO_VIDEO_URL]` in `launch-kit/HUMAN-RUNBOOK.md`.
