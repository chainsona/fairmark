# FairMark Promo Video Review (`landscape` 1920x1080, v2 rework)

## What changed from v1
- v1 fault: half of most frames was empty black, the product was redrawn as small HTML panels, several holds ran 3-5 s with nothing changing, and there was no music.
- v2 keeps Storyline A (The $27.50 Trap) and its numbers, and rebuilds every shot. Product shots are the real Seeker screenshots filling the frame at 1.6x; type beats fill 60-90% of the width; the film is cut to a music bed.
- Removed invented UI from v1: the guardrail's "Pool $1.6K / Top10 83% / High Price Impact" metric row and the "Overpay blocked before Seed Vault signs" button do not exist in the app. The guardrail now carries the app's own copy from `apps/mobile/components/trade-sheet.tsx`.
- Removed v1's redrawn 7D curve (it was drawn rising in Acid Volt; the real one falls, in crimson). The real chart is shown.

## Creative calls
- Music is the clock: quiet ticking for the problem (0-12 s), build under the consensus reveal (12-16 s), the drop lands on the `#1 NVDAX BEST MINT` card at 16.0 s, final hit under the F. dot at 29.0 s.
- Two mirrored numbers carry the story: crimson `$27.50 extra cost per $100` on black at 4.0 s, black `+$13.75 on a $50 swap` on Acid Volt at 24.0 s.
- Reveals inside real UI are masks wiping off the real pixels (chart, price spectrum, legends, pool bar). Nothing in the product shots is redrawn except the guardrail state, for which no screenshot exists.
- Storylines not built: B (One Frame, 69 Venues) and C (From Tweet to Verified Swap), see `STORYLINES.md`.

## Measured vs looked at
- Measured: `npx hyperframes check --json` (0 errors); `ffprobe` on the render (32.0 s, 1920x1080, 30 fps, h264 + aac); `npx hyperframes audio` on the render (integrated -15 LUFS, true peak -1.1 dBTP, no clipping).
- Looked at: beat frames, the five cut strips and the 360 px phone sheet from `snapshot --review`, plus a 1 fps contact sheet of the rendered file.
- Not heard: the music take and the mix were measured, never listened to. Two takes were generated (ElevenLabs Music, composition plan in `assets/music/plan.json`); take 1 is in the film because it ends on a hit at 29.0 s, take 2 runs on to the last frame. Listen before publishing.

## Warnings kept on purpose
- `line_unread` on the guardrail body (14 words, 1.8 s): it is the app's own sentence and stays verbatim; the viewer needs `+2755.5 bps` and `$27.50 extra cost per $100`, both already established by the hook.
- `contrast_aa_failure` on the sheet's mint address: the app's own `textMuted` colour, kept faithful.

## Weakest shot
- `s5-seeker` (2.6 s): the only shot where the real screen is small, inside a plain bezel rather than real hardware. A physical Seeker photo or a screen recording would make it land.
- Missing source: a real screenshot of the Overpay Guardrail state. With one, the rebuilt sheet in `s4-guardrail` can be replaced by the real pixels.
