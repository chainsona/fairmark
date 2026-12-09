# FairMark judge's cut: spec

`beats.py` holds the beats (narration, footage, intent); `build.py` turns them into the HyperFrames project (phone tracks, `compositions/`, `index.html`). Edit those two, never the generated files.

```bash
python3 beats.py                                                   # storyboard.json
python3 ~/.claude/skills/motiongen/scripts/motiongen.py voice storyboard.json -o assets/voiceover.wav --retime
python3 build.py                                                   # reads storyboard.retimed.json + assets/voiceover.words.json
npx hyperframes check --json && npx hyperframes render -o ../fairmark-judges-cut-1080p.mp4
```

GOAL:    A Superteam Earn judge sees, in under three minutes and on a real Solana Seeker, one concrete case: Circle stock on Solana sold at $45.25 on one token and $57.99 on another, and FairMark finds the fair price, stops the overpay and switches to the right token in one tap. Then what makes it Seeker-native. Value and product only: no tech-stack chapter, the GitHub link on the end card is enough (owner, 2026-12-08). Right after the hook the film introduces the builder, Soona, in the owner's own words (founder of Maikers, Superteam mentor, Solana Turbine alumni, hackathon winner) beside his X profile picture (@chainsona, `assets/images/soona-pfp.jpg`, 400 px original from X), and tells why FairMark exists: he nearly overpaid for a stock on Solana himself. The Seeker Pass shot calls back to it and the end card says "Built by Soona · @chainsona" (owner, 2026-12-09: AI voice in third person, intro after the hook, X profile picture as the visual).
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps, 135.0 s (2:15, cap is 3:00; under X's 2:20 limit for free accounts). `../fairmark-judges-cut-1080p.mp4`.
FOOTAGE: Real screen recordings, read-only, `footage/jc-*.mp4` (adb screenrecord on Seeker SM02E4060322950, FairMark v1.0.1, mainnet, live CoinGecko data).
         flow, traps: Mon Dec 7 2026, 8:20 p.m. ET (Tue 02:20 CET), during the 23/5 daily pause. markets, seeker, share: Tue Dec 8, 1:45 a.m. ET.
         Clean status bar (Android demo mode, 9:41, full battery) and Do Not Disturb were on for the recordings only and turned off after (zen_mode 0, sysui_demo_allowed 0).
         No signing: nothing was confirmed, swapped or stamped. `footage/rec.py` is the recorder (taps, swipes, log of action times).
         `assets/clips/*.mp4`: 30 fps constant, 960 x 2136, last frame held 6 s. `build.py` cuts `assets/phone-app.mp4` and `assets/phone-seeker.mp4` so each beat plays its footage from the beat start and holds the last frame to the beat end.
VOICE:   ElevenLabs `eleven_v4`, voice Brian, one take per beat, placed at beat start + 0.15 s (motiongen). Draft voice: the owner may re-record later with the same beats.
SOUND:   Voice at 1.0, ElevenLabs Music bed at 0.2 (`assets/music/plan.json`, seed 7, 134 s, steady under the voice, a warmer [Builder] section under the Soona intro; the groove carries under the end-card voice and decays to silence from 131 s. Made for the 134 s cut: "founder of Maikers" added 1.2 s to the intro afterwards, so later sections land 1.2 s early and the last second of the end card has no music; not regenerated to stay inside the daily music budget. No single hit on the end card in this take; a seed 8 try at 123 s cut off hard and was not kept). Soft clicks (0.35) on the 11 visible taps only. No whooshes, risers or drops.
LOOK:    Same identity as promo v3: OLED black, Acid Volt #D4FF00 glow behind the phone, crimson #FF453A for the overpay. Space Grotesk 700 headlines and numbers, Plus Jakarta Sans lines, JetBrains Mono figures. Sentence case only; nothing under 28 px outside the phone.
         Real Seeker frame (`../shared/images/seeker-frame.png`). Touches are white tap dots with a ripple, swipes a dot that travels; never a cursor.
NUMBERS: Every figure on screen and in the voice is read off the footage: 59 venues, consensus mark $45.29, 4 issuers use "crcl", #1 CRCLX $45.25 -8.8 bps, #2 CRCLON $57.99 +2803.3 bps, #3 CRCL Backpack $45.34, #4 CRCL Securitize $45.57,
         guardrail ~$28.12 extra per $100 and 67.58% price impact, $50 -> 0.8623 CRCLON vs 1.1050 CRCLX (+28%), est. savings +$14.06, Traps Excluded (9), Helix $5,101 OI vs $0.27M vol, NVDAX mint Xsc9qv…9qEh -> NVDA 4 Solana mints.

## Beats (timing from storyboard.retimed.json)

| Beat | Time | Footage (clip in out) | Voice |
| --- | --- | --- | --- |
| hook | 0:00.0-0:09.4 | still: four CRCL mints, crimson ring on CRCLON | On Monday night, after Wall Street closed, Circle stock on Solana sold for forty-five dollars on one token, and fifty-eight on another. |
| same | 0:09.4-0:15.5 | same still, push in | Same company. Same ticker. Pick the wrong one, and you pay twenty-eight percent more. |
| soona | 0:15.5-0:28.0 | still: X profile picture in a circle, name, handle, the owner's four lines | Meet Soona: founder of Maikers, Superteam mentor, Solana Turbine alumni, hackathon winner. He nearly overpaid for a stock on Solana himself, so he built FairMark. |
| intro | 0:28.0-0:34.4 | flow 0.0 4.3 | FairMark runs on the Solana Seeker, and shows you the real price before you swap. |
| consensus | 0:34.4-0:43.4 | flow 4.3 8.6 | Tap a stock. FairMark pulls fifty-nine trading venues from the CoinGecko API, and boils them down to one fair price. |
| collision | 0:43.4-0:52.0 | flow 8.6 12.3 | Four issuers sell a token called C R C L. FairMark flags the clash, so you know which one you are buying. |
| ranked | 0:52.0-1:03.4 | flow 12.1 15.7 | Then it ranks every Solana token against that fair price. Number one sits within a tenth of a percent. Number two, from Ondo, is twenty-eight percent above it. |
| guardrail | 1:03.4-1:14.0 | flow 15.75 23.6 | Tap the expensive one, and FairMark steps in. The overpay guardrail shows twenty-eight dollars of extra cost per hundred, and a sixty-eight percent price impact. |
| switch | 1:14.0-1:25.0 | flow 23.24 30.0 | One tap switches to number one. Same fifty dollars, twenty-eight percent more shares, about fourteen dollars saved. Confirm hands the trade to Seed Vault to sign. |
| traps | 1:25.0-1:37.0 | traps 0.0 7.4 | Some venues fake their volume, like a quarter million dollars traded on five thousand dollars of open interest. FairMark drops them from the price: nine for Circle that night. |
| share | 1:37.0-1:48.0 | share 0.0 11.0 | And it lives on the phone. See a token address on X or Telegram? Share it to FairMark, and the ranked list opens. |
| markets | 1:48.0-1:54.4 | markets 2.9 8.8 | Markets lists tokenized stocks, E T Fs and commodities, sorted by volume. |
| pass | 1:54.4-2:08.2 | seeker 0.0 10.4, then hold; push in on soona.skr on "That's" | Connect with Seed Vault, and FairMark reads your dot S K R name, checks your Seeker Genesis Token, and hides your balances with one tap. That's soona dot S K R. Soona built FairMark on this phone. |
| close | 2:08.2-2:15.0 | end card | FairMark. See the real price, before you swap. |

Taps and numbers land on the spoken word (`assets/voiceover.words.json`): the "59" on "fifty-nine", "+$28.12" on "twenty-eight dollars", "+$14.06" on "fourteen", the Hide tap on "hides".

## Copy for the owner to check

New lines on screen (sentence case, no labels or kickers): "Same company. Same ticker.", "One fair price", "One ticker, four issuers" with "tokens called CRCL" and the logos of the four issuers the app lists under SYMBOL COLLISION (Robinhood, Securitize, Dinari, Backpack; `assets/logos/`, each from the company's own website header, recoloured to one light grey), "Ranked against the fair price", "Overpay guardrail", "One tap to #1", "Confirm opens Seed Vault to sign", "Fake volume, dropped", "Share any Solana mint", "Markets by volume", "Built for Seeker", "Built by Soona · @chainsona" (end card; the handle is the `builtBy` variable, swap to @fairmark_trade there). Soona intro: "Soona", "@chainsona", and the owner's own lines "Founder at Maikers", "Mentor @superteam", "Alumni @solanaturbine", "Hackathon winner" (owner, 2026-12-09). Voice says "Maikers" as "Makers" (`pronounce` in `beats.py`). "Scaling agentic economy" from the X bio is left out of this film: it is not about FairMark.
Reused, already shipped: "Stop overpaying for Solana stocks." (promo v3), "See the real price." (tagline), fairmark.trade, "Data by Coingecko API". The whole voice script above is new.

## YouTube (upload settings)

Published 2026-12-09: https://youtu.be/pvWQ-ZTdhus (the 135 s render), submitted the same day to Superteam Earn Long Tail as the demo video. The owner chose to submit without a recorded Seed Vault connect/sign shot (see "Owner shots" below).

Title: `FairMark: Stop overpaying for Solana stocks (Seeker demo)`. Thumbnail: `thumb-youtube-1280x720.jpg` (frame 0). Not made for kids; altered content: no (real footage, AI narrator imitates no real person); category Science & Technology.

Chapters (YouTube drops all chapters if one is under 10 s, so short beats are merged and the end card stays in the last chapter):

```
0:00 Same stock, two prices
0:15 Meet Soona, the builder
0:28 One fair price from 59 venues
0:43 Four issuers, ranked mints
1:03 Overpay guardrail
1:14 One-tap switch to #1
1:25 Fake-volume traps
1:37 Share Sheet and Markets
1:54 Seeker Pass and Seed Vault
```

## Owner shots still to record (signing is never automated)

1. Seed Vault signing: on the CRCLX trade sheet tap Confirm, approve in Seed Vault (small amount or devnet), keep the confirmation.
2. Optional: Stamp Consensus Proof On-Chain, then the Solscan transaction page.

To add one: put the recording in `footage/`, convert it like the others (`ffmpeg -i footage/X.mp4 -vf "fps=30,tpad=stop_mode=clone:stop_duration=6,scale=960:2136:flags=lanczos,format=yuv420p" -c:v libx264 -crf 17 -g 15 -an assets/clips/X.mp4`), add a beat after `switch` in `beats.py` with its narration and `"phone": ("X", in, out)`, add its touches to `TOUCHES` in `build.py`, then run the voice and build commands above. The cut stays under 3:00 with up to ~45 s added (under X's 2:20 with up to ~5 s).

BANNED:  A tech-stack or architecture chapter (owner, 2026-12-08: GitHub is enough); the AI voice speaking as Soona in first person (it talks about Soona; a first-person line needs Soona's own recording); pill or chip labels, eyebrow kickers, tracked caps labels, grid backgrounds (owner, 2026-12-07); fades from black on frame 0; whoosh / riser / drop effects; a cursor on a phone; invented UI or numbers; automated signing, swaps or memo stamps.
QA:      `npx hyperframes check --json`: 0 errors, 0 warnings. Snapshot review of every beat (REVIEW.md). ffprobe 135.0 s. Loudness measured on the render.
