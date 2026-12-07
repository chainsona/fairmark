# FairMark promo v3, square review

Render: `../fairmark-promo-v3-square-1x1.mp4`. Source: `../shared/build.py`.

## Measured
- `npx hyperframes check --json`: 0 errors; lint, runtime, layout, audio clean.
- Remaining warnings are the rebuilt guardrail sheet inside the phone: its title and body read under the 28 px floor and leave after ~1 s, because the real NVDAX sheet replaces it on the "Switch to #1" tap. It is app UI on a phone, shown as evidence; the headline carries the message.
- ffprobe: 1080 x 1080, h264 + AAC, 28.000 s, 30 fps.
- `npx hyperframes audio`: music from 0.02 s (no silent start), -12.5 LUFS integrated, true peak -1.9 dB, no clipping, quiet tail 26.4-28.0 s under the held end card.

## Looked at
- Snapshots of every shot (hook, ledger, traps, consensus A/B/C, guardrail sheet, pose E, payoff, Seeker, end card) and frames either side of every cut.
- Frame 0 is a finished thumbnail: lockup, headline, +$27.50, source line, Seeker on the consensus screen with the NVDAON ring. Exported to `../thumbnails-v3/`.
- Fixed during review: the traps card sub-line wraps inside its card; the phone is whole in frame on traps, consensus and guardrail (it had cropped app numbers at the right edge); the Seeker phone no longer touches the chips.

## Owner feedback
- 2026-12-07: no pill / chip labels. Removed the "Solana Seeker" chip from the hook, the "Global consensus mark" and "Overpay guardrail" kickers, and the Seeker and end-card chips; CoinGecko attribution is now a plain gecko + text line. Domain is fairmark.trade.
- Then: grid background dropped (plain black + glow); caps labels dropped from the cards; payoff label "Est. savings vs worst mint" kept as plain sentence case because it marks +$13.75 as an estimate.

## Not heard
- The music (ElevenLabs take 2) and the four tap clicks were measured, not listened to.
