# FairMark promo v3: spec (all three cuts)

`shared/build.py` is the source. It writes `../landscape`, `../vertical` and `../square` (index.html, compositions/, assets/). Edit the generator, run `python3 launch-kit/video/shared/build.py`, never hand-edit the generated scene files.

GOAL:    A Solana trader feels the cost of buying the wrong NVDA mint (+$27.50 per $100 on NVDAON) in the first frame, and sees FairMark on a real Solana Seeker switch them to the #1 mint in one tap.
OUTPUT:  HyperFrames, 30 fps, three cuts of one story: 1920 x 1080 (landscape), 1080 x 1920 (vertical, TikTok / Reels / Shorts), 1080 x 1080 (square, X feed).
TIME:    28.0 s = 840 frames. Music is the clock: ElevenLabs take 2 (`music/plan.json`), drives from frame 0, kicks on every 0.5 s, short break 15.0-15.6 s, final impact 24.0 s, tail to 28.0 s.
SOUND:   Music bed at 0.8. Only four effects: one soft click (0.45) on each on-screen tap, 15.5 / 17.0 / 18.5 / 21.75 s. No whooshes, risers, thuds or drops (v2 feedback: "sound effect annoying").
LOOK:    Carbon Monolith, the identity in `design/brand/logo/manifest.json`: OLED black (no grid), Acid Volt #D4FF00 light behind the phone, crimson #FF453A for the trap.
         Mark: the F. (`M52 34H204L180 76H98V112H174L152 152H98V222H52V34Z` + Acid dot at 178,196 r26), wordmark FAIRMARK in Space Grotesk 700 tracked 0.12-0.14em. Tagline "See the real price." Domain fairmark.trade.
         CoinGecko attribution as the app shows it: gecko lockup + "Data by Coingecko API".
         Type: Space Grotesk 700 for display, Plus Jakarta Sans for UI, JetBrains Mono for numbers and card sub-lines; no caps labels. Nothing meant to be read under 28 px.
DEVICE:  The real Solana Seeker: `images/seeker-frame.png` (1108 x 2276) built by `device/build_seeker_frame.py` from the Seeker press render, display cut out at (72, 64) 964 x 2145, radius 104, camera hole drawn on top.
         Store screenshots (1200 x 2670) sit under the glass at 964/1200. Touches are white tap dots with a ripple, never a mouse cursor.
         Screens: `shot-consensus` (NVDA consensus), `shot-traps` (#4 NVDAON + Traps Excluded), `shot-execution` (NVDAX trade sheet), `shot-home`, `shot-pass` (Seeker Pass, status bar 9:41 from shot-home).
         One rebuilt state: the Overpay Guardrail sheet (copy and sizes from `apps/mobile/components/trade-sheet.tsx`, avatar and controls cropped from shot-execution).
HOOK:    Frame 0 is the thumbnail, complete: lockup, "Stop overpaying for Solana stocks.", crimson +$27.50, "extra cost per $100", "NVDAON +2755.5 bps vs global consensus", Seeker on the consensus screen with a crimson ring on NVDAON. The camera moves from the first frame; nothing fades in.
SHOTS:   S1 0.0-2.5   hook        thumbnail frame, slow push, ring and pulse on the beats
         S2 2.5-6.0   ledger      "Same ticker. Four Solana mints.", 4 mints on the half beats, NVDAON floods crimson 4.0 s, "$27.50 extra cost per $100" 4.25 s
         S3 6.0-10.0  traps       Seeker rises on Traps Excluded, "Raw averages lie.", two wash-volume boxes, six venues struck on the half beats, card "69 venues / 6 wash-vol traps blocked" 8.25 s, push in
         S4 10.0-15.0 consensus   "See the real price.", chart, spectrum and legends wipe on, camera lands on #1 NVDAX at 12.05 s, Acid ring 12.5 s, card "$27.50 saved per $100 vs worst mint"
         S5 15.0-20.5 guardrail   tap NVDAON 15.5 s, guardrail sheet rises, tap "Switch to #1" 17.0 s, real NVDAX sheet, savings ring 18.0 s, tap Confirm 18.5 s, the button floods into the Acid payoff "+$13.75 on a $50 swap", black shutter
         S6 20.5-24.0 seeker      whole Seeker rises, "Built for Solana Seeker", plain line "SGT · SKR · Seed Vault", tap the Seeker tab 21.75 s, Seeker Pass pushes in
         S7 24.0-28.0 endcard     F. drops, dot snaps on the 24.0 s impact, FAIRMARK wipes on, "See the real price.", white fairmark.trade pill, plain CoinGecko attribution line, still from 25.5 s
FORMATS: landscape  text left, phone right; 120 px margins.
         vertical   all text inside the box every platform leaves clear: x 120-888, y 288-1248, and x <= 780 below y 840 (TikTok, Reels, Shorts tables in the HyperFrames check).
                    The phone is picture and may run under the platform UI. A black mast hides the top of the phone under the headline. The consensus card takes the headline's place at 12.5 s so it never covers the ring.
         square     text left, phone right and whole in frame.
BANNED:  Pill or chip labels (dot + tracked caps in a rounded box) anywhere, eyebrow kickers above headlines, and caps labels in cards (owner, 2026-12-07); a thumbnail that needs the video to start; fades from black; whoosh / riser / drop effects; a mouse cursor on a phone; a flat bezel instead of the real Seeker; the old lockup or domain; invented UI or metrics; text under 28 px outside the phone; titles drifting after they land.
QA:      `npx hyperframes check --json` in each project: 0 errors, 0 layout warnings. Snapshot review of every shot in every cut. ffprobe 28.0 s. `npx hyperframes audio` on each render.
