# FairMark Promo Video Review (`landscape` 1920x1080)

## Creative Calls
- Built **Storyline A — The +$27.50 Trap** (32.0s, 30 fps, `data-motion-blur="on"`), cycling 3 distinct visual worlds: Stark White `#FFFFFF` shock opener -> `#000000`/`#141417` Carbon Monolith real UI panels (live CoinGecko NVDA `$133.98` / 69 venues / `NVDAX +5.6 bps` vs `NVDAON +2,755.5 bps` / Hotcoin & Bitrue wash-OI exclusion / Jupiter GoonFi V2 `$50 -> 0.3730 NVDAX`) -> real physical Solana Seeker captures (`seeker-home.png`, `seeker-pass.png`) -> performed `F.` equilibrium end card.
- Storylines not built (saved in `STORYLINES.md`): **B — One Frame, 69 Venues** (single fixed hairline match-cuts) and **C — From Tweet to Verified Swap** (Android Share Sheet continuous take).

## Pass-1 Review Fixes Applied
- `t=1.78s & 4.85s · s1-hook` (P0): `#s1-white-stage` remained visible behind `#s1-black-stage`, causing layout overlap + white sliver on whip exit -> hid `#s1-white-stage` at `1.45s` after curtain covers frame and switched `#root` ground to `#000000`.
- `t=0s · s2/s3/s4` (P0): 5 `gsap_timeline_set_initial_hide` warnings -> moved initial hidden/zero states to immediate `gsap.set(...)` outside paused timelines; removed 1-frame black cut gaps at `5.0s` / `10.2s` / `16.2s`.
- `t=16.38s · s4-guardrail` (P1): `.s4-guard-metrics` dipped to 27px during 0.96 scale -> bumped to 31px and pulsed 1.0 -> 1.02 -> 1.0.
- `t=23.1s · s5-seeker` (P1): opacity fade on `#s5-white-peel` produced a muddy mid-gray transition frame -> replaced with razor-sharp vertical shutter wipe (`y: 0 -> -1080`, `expo.out`).
- `t=0–1.4s & t=29.5s · s1/s6` (P1): tightened Frame-0 opener to `WEEKEND GAP` / `Solana trades 24/7.` (+0.3s longer hold) and brought End Card CoinGecko attribution in at `1.15s` for >3.0s hold.

## Measured vs Looked At
- **Measured:** `npx hyperframes check --json` (lint, runtime, layout, motion, contrast, craft, audio), `ffprobe` duration/codec, and `npx hyperframes audio <mp4> --json` (loudness, true peak, hit timestamps).
- **Looked at:** `review-beats.jpg`, `review-phone.jpg` (360px phone legibility), and seam contact strips `review-seam-01..05.jpg`.
- **Not heard:** Audio track was verified via signal measurement (`hyperframes audio`), not listened to on speakers; SFX only (no music bed since HeyGen CLI is not signed in — drop any track as `assets/music.mp3` and mount `<audio id="music" ...>` in `index.html` to add a bed).

## Weakest Shot & Future Iteration
- `s2-traps` right-side ejection to `$133.98` consensus lock is clean and readable, though adding a brief live OI-weighted ticker convergence counter before `$133.98` locks would make the math even more tactile with an extra 1.5s budget.
