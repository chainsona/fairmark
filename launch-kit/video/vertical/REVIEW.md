# FairMark Promo Video Review (`vertical` 1080x1920)

## Creative Calls
- True 9:16 vertical recomposition of **Storyline A — The +$27.50 Trap** (30.0s, 30 fps, `data-motion-blur="on"`): single-column vertical hierarchy, 2x2 mint grid, stacked Spread Ruler + `#1 NVDAX` MintCard, full vertical TradeSheet with 64px vector cursor rescue, centered real physical Seeker Home Cockpit (`seeker-home.png`), and stacked `F.` End Card.
- Safe-area padding set to `288px 156px 640px 92px` across all 6 scenes to stay clear of TikTok, Instagram Reels, and YouTube Shorts overlays.

## Measured vs Looked At
- **Measured:** `npx hyperframes check --json` (0 errors across lint, runtime, layout, motion, contrast, craft, audio), `ffprobe` duration/codec, and `npx hyperframes audio <mp4> --json`.
- **Looked at:** `review-beats.jpg` and seam strips `review-seam-01..05.jpg`.
- **Not heard:** Audio verified via signal analysis (`hyperframes audio`), not speaker playback; offline SFX only (drop an `.mp3` bed into `assets/` to layer music).
