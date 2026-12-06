# FairMark — Human Owner Runbook & Placeholder Registry

Every item below requires **you (human owner)** because it touches account credentials, public visibility toggles, live video capture, or posting from your own social handle. Everything else—API proxy, brandkit, vector logos, APK, copy, and live post generator—is already built and live.

---

## 1. Master Placeholder Registry (Find & Replace Before Publishing)

Search `launch-kit/` for `[HUMAN:` to locate every field to fill in once:

| Placeholder | What To Put There | Where Used |
|---|---|---|
| `[HUMAN: @X_HANDLE]` | Your public X handle (e.g. `@MaikersHQ` or `@fairmark_app` — keep zero real-name refs) | All calendars, Superteam form, dApp Store |
| `[HUMAN: GITHUB_REPO_URL]` | `https://github.com/MaikersHQ/fairmark` (once flipped public) | Superteam form, GitHub Release, X Launch Thread |
| `[HUMAN: APK_RELEASE_URL]` | Direct GitHub Release `.apk` download URL after running Step 2 below | Superteam form, Launch Day Thread, Discord/TG |
| `[HUMAN: DEMO_VIDEO_URL]` | Unlisted YouTube / Loom / X Video link to your <=3 min physical Seeker walkthrough | Superteam form, README, Launch Day Thread |
| `[HUMAN: SUPERTEAM_SUBMISSION_URL]` | Live Superteam Earn submission link after submitting Step 5 | Day 10 X post & Discord check-in |
| `[HUMAN: SUPPORT_EMAIL]` | Public support inbox (e.g. `support@maikers.com`) | Solana dApp Store Publisher Portal |
| `[HUMAN: DAPP_STORE_URL]` | Solana dApp Store listing link once approved post-hackathon | Phase 2 posts (`02-post-hackathon-growth-engine.md`) |

---

## 2. Pre-Launch Checklist (Do Once — ~25 Minutes Total)

### Step A — Flip Repo Public & Set GitHub Social Preview (2 min)
1. Open `https://github.com/MaikersHQ/fairmark/settings`.
2. Scroll to **Danger Zone -> Change repository visibility -> Make public** (zero secrets or personal-name refs exist in code or git history—already audited).
3. Under **Settings -> General -> Social preview -> Edit -> Upload an image**, upload:
   - `design/brand/og-github-1280x640.png`

### Step B — Publish GitHub Release `v1.0.0` with Standalone Seeker APK (2 min)
Run from repo root (copy body from `launch-kit/03-submission-and-store-copy.md`):
```bash
gh release create v1.0.0 \
  fairmark-v1.0.0-seeker.apk \
  --repo MaikersHQ/fairmark \
  --title "FairMark v1.0.0 — Solana Seeker Release" \
  --notes-file launch-kit/release-notes-v1.0.0.md
```
Copy the resulting APK asset URL into `[HUMAN: APK_RELEASE_URL]`.

### Step C — Ready-to-Post Promo Videos + Optional <=3 Min Physical Seeker Walkthrough
- **Promo Videos (ALREADY RENDERED & READY FOR X / REELS / SHORTS / SUPERTEAM):**
  - Widescreen `1920×1080` (`32s`, 30fps, H.264 + AAC `-16 LUFS`): `launch-kit/video/fairmark-promo-1080p.mp4`
  - Vertical `1080×1920` (`30s`, 30fps, TikTok/Reels/Shorts safe-banded): `launch-kit/video/fairmark-promo-vertical-9x16.mp4`
  - Editable HyperFrames sources: `launch-kit/video/landscape/` and `launch-kit/video/vertical/` (drop any custom `.mp3` track into `assets/` to layer background music over the built-in SFX).
- **Optional Full <=3 Min Physical Seeker Walkthrough (10 min):**
  Follow `launch-kit/04-demo-video-script.md` shot-by-shot. Record crisp 1080p directly over USB ADB while narrating:
```bash
# Start recording (max 180s; Ctrl+C to stop cleanly)
adb -s SM02E4060322950 shell screenrecord --bit-rate 12000000 --time-limit 175 /sdcard/fairmark-demo.mp4
# Pull recording to Desktop
adb -s SM02E4060322950 pull /sdcard/fairmark-demo.mp4 ~/Desktop/fairmark-demo.mp4
```
- **Pro tip:** Also film 15 seconds of your physical Seeker hardware showing the FairMark home-screen icon + Android Home Widget + Seed Vault thumbprint confirmation on your phone camera if you want maximum hardware credibility for judges!
- Upload to X Video (for launch thread) + YouTube/Loom (for Superteam submission link) -> paste into `[HUMAN: DEMO_VIDEO_URL]`.

### Step D — Optional Profile & X Account Setup (5 min)
If creating a dedicated `@fairmark_app` X account (or refreshing `@MaikersHQ` header for launch week):
- **Avatar:** `apps/mobile/assets/images/icon.png` (1024×1024 Carbon Monolith F-Mark)
- **Header Banner (1500×500):** `design/brand/02-og-launch-banner.png` (crops cleanly center-aligned)
- **Bio:** `See the real price. Pre-trade execution for tokenized stocks on Solana Seeker. 70+ venues, fake-OI filtering, 1-tap Seed Vault swaps. Data by @coingecko_api.`
- **Link:** `https://github.com/MaikersHQ/fairmark` (later `https://fairmark.maikers.com` or Solana dApp Store link)

### Step E — Submit on Superteam Earn Before Dec 15, 23:59 UTC (5 min)
1. Go to `https://superteam.fun/earn/hackathon/long-tail` -> select **Seeker Mobile Apps with Coingecko Data** track.
2. Paste filled copy from `launch-kit/03-submission-and-store-copy.md`.
3. Attach:
   - `[HUMAN: GITHUB_REPO_URL]`
   - `[HUMAN: APK_RELEASE_URL]`
   - `[HUMAN: DEMO_VIDEO_URL]`
   - Live API health proof: `https://fairmark.maikers.com/health`
   - Screenshots: `docs/screenshots/seeker-home.png`, `docs/screenshots/seeker-markets.png`, `docs/screenshots/seeker-nvda-consensus.png`, `docs/screenshots/seeker-nvda-traps.png`, `docs/screenshots/seeker-nvda-execution.png`, `docs/screenshots/seeker-pass.png`, `docs/screenshots/seeker-share-resolver.png`, plus `design/brand/01-brandkit-master.png`.

---

## 3. Daily Operating Loop (Hackathon Dec 6–15 & Post-Hackathon)

1. **Before posting any live data tweet**, run our automated generator to pull real-time numbers from `https://fairmark.maikers.com`:
   ```bash
   node scripts/generate-spread-post.mjs
   ```
   It fetches live `NVDA`, `TSLA`, `AAPL`, `XAU`, and `SPY` spreads, fake-OI traps, and savings math directly from your live Analyst Pro backend and outputs ready-to-paste X copy with mandatory `Data by @coingecko_api` attribution!
2. **Every post:** Keep CoinGecko API attribution (`Data by @coingecko_api` or visible footer in screenshots) and note that FairMark computes consensus marks, rankings, and risk labels.
3. **Engage in the first 30 minutes:** Reply thoughtfully on active Solana tokenized-stock threads (`@xStocksFi`, `@Backpack`, `@solana`, `@SolanaFloor`, `@orca_so`) with live data screenshots—never spam links.

---

## 4. Post-Hackathon Solana dApp Store Submission (Dec 16–20)

1. Sign release APK with your production upload keystore (replace debug signing key in `apps/mobile/android/app/build.gradle` before dApp Store publishing—never commit keystore or passwords!).
2. Open Solana Mobile Publisher Portal (`https://publish.solanamobile.com`).
3. Paste listing copy from `launch-kit/03-submission-and-store-copy.md` and upload:
   - App Icon: `apps/mobile/assets/images/icon.png` (1024×1024)
   - Feature Banner: `design/brand/02-og-launch-banner.png`
   - Phone Screenshots: `docs/screenshots/seeker-*.png`
4. Once live, drop `[HUMAN: DAPP_STORE_URL]` into Phase 2 posts and DM/reply to `@0xC00per` (*Weekly Top 5 Seeker dApps*) and `@beeman_nl`.
