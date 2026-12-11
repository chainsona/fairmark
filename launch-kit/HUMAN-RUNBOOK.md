# FairMark — Human Owner Runbook & Launch Checklist

Status as of **Tue Dec 8, 2026**: infrastructure, public repository, production-signed APK, **Solana dApp Store listing (`v1.0.1` live and installable on Seeker)**, promo v3 videos, and bespoke social visual assets are **all shipped**. Only 3 human-only actions remain below—the deadline ones are now the binding constraint, not the store.

---

## 1. Completed Milestones (Already Live)

- [x] **Public GitHub Repository:** `https://github.com/fairmarktrade/fairmark` (`All Rights Reserved`, GPG-signed history, zero secrets)
- [x] **GitHub Release `v1.0.0` APK (`42.7 MB`, `arm64-v8a`, `O=Soona` signed):** `https://github.com/fairmarktrade/fairmark/releases/tag/v1.0.0`
- [x] **Live Hosted Proxy & Pages:** `https://fairmark.trade` (`/health`, `/privacy`, `/terms`, CoinGecko Analyst Pro active)
- [x] **Solana dApp Store `v1.0.1` Live:** approved and installable on Seeker — Mainnet Release NFT [`Hgx9rukw3kmAJTYnMTFm9VRwPss2cxUQwdDg6ZjK9MR3`](https://solscan.io/token/Hgx9rukw3kmAJTYnMTFm9VRwPss2cxUQwdDg6ZjK9MR3), install deep link `solanadappstore://details?id=com.fairmark.seeker`, shareable page [`fairmark.trade/install`](https://fairmark.trade/install)
- [x] **Promo v3 Motion Films Ready:** `launch-kit/video/fairmark-promo-v3-1080p.mp4` (`16:9`), `fairmark-promo-v3-vertical-9x16.mp4` (`9:16`), `fairmark-promo-v3-square-1x1.mp4` (`1:1`) + `launch-kit/video/thumbnails-v3/`
- [x] **Bespoke Social Visual Pack Ready:** `launch-kit/social-assets/` (`01`–`06` 16:9 cards + `x-header-1500x500.png`)

---

## 2. Remaining Human-Only Actions (Before Tue Dec 15, 23:59 UTC)

### Action 1 — Record `<= 3 min` Physical Seeker Demo Video & Submit Superteam Form (~15 min)
1. Follow [`launch-kit/04-demo-video-script.md`](./04-demo-video-script.md) shot-by-shot on physical Seeker (`SM02E4060322950`):
   ```bash
   adb -s SM02E4060322950 shell screenrecord --bit-rate 12000000 --time-limit 175 /sdcard/fairmark-demo.mp4
   adb -s SM02E4060322950 pull /sdcard/fairmark-demo.mp4 ~/Desktop/fairmark-demo.mp4
   ```
2. Upload to YouTube (Unlisted/Public with `launch-kit/video/thumbnails-v3/fairmark-promo-v3-thumb-youtube-1280x720.jpg`) or Loom.
3. Paste the video URL into the open Superteam Earn **`Seeker Mobile Apps with Coingecko Data`** form (`Demo video*`) and click **Submit**.
4. Copy the resulting submission URL into `[HUMAN: SUPERTEAM_SUBMISSION_URL]` in `launch-kit/01-hackathon-calendar-dec6-15.md` (Day 9 Tweet 5/5).

### Action 2 — Optional Profile & GitHub Social Preview Polish (~3 min)
- **GitHub Social Preview (`Settings -> General -> Social preview`):** upload `design/brand/og-github-1280x640.png`
- **X Header Banner (`@chainsona` sprint · `@fairmark_trade` product hub):** upload `launch-kit/social-assets/x-header-1500x500.png` (exact `1500×500`, left-bottom avatar safe)
- **X Avatar (`@fairmark_trade`):** upload `publishing/assets/icon-512.png`

### Action 3 — Execute the 9-Day Social Schedule (`Mon Dec 7 – Tue Dec 15`)
1. Open [`launch-kit/01-hackathon-calendar-dec6-15.md`](./01-hackathon-calendar-dec6-15.md) and post **Day 1 (TODAY, `15:00 UTC` / `16:00 CET`)** with `launch-kit/video/fairmark-promo-v3-1080p.mp4`.
2. Before **Day 6 (Sat Dec 12)** or any live-data post, pull fresh numbers from `fairmark.trade`:
   ```bash
   node scripts/generate-spread-post.mjs
   ```
3. Cross-post Day 1 + Day 9 into Solana Mobile Discord `#showcase` and Superteam Long Tail Telegram (`https://t.me/+uEoXo_kXpe84NjM9`).

---

## 3. Remaining Placeholders (`launch-kit/`)

| Placeholder | Fill When | Where Used |
| --- | --- | --- |
| `[HUMAN: SUPERTEAM_SUBMISSION_URL]` | Immediately after Action 1 Submit | `launch-kit/01-hackathon-calendar-dec6-15.md` (Day 9 Tweet 5/5) |
| ~~`[HUMAN: DAPP_STORE_URL]`~~ | **Resolved 2026-12-08:** `v1.0.1` approved. Use `https://fairmark.trade/install` in posts; the raw deep link `solanadappstore://details?id=com.fairmark.seeker` only resolves on a device with the dApp Store and is not clickable on X | `launch-kit/01-hackathon-calendar-dec6-15.md` (Day 2), `launch-kit/02-post-hackathon-growth-engine.md` (Week 3) |
