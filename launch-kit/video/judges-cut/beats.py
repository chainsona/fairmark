"""Judge's cut beats: narration, phone footage and callouts, in order.

    python3 launch-kit/video/judges-cut/beats.py      # writes storyboard.json for motiongen voice

Durations here are first estimates; `motiongen voice --retime` lengthens any beat whose take is
longer, and build.py reads storyboard.retimed.json (or storyboard.json) for the final timing.

Every number in the narration and callouts is read off the recorded footage (footage/*.mp4,
Seeker SM02E4060322950, Mon Dec 7 2026, 8:20 p.m. ET, FairMark v1.0.1, mainnet, CoinGecko live).
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

# phone: (clip, in, out) seconds in assets/clips/<clip>.mp4 (30 fps, tail held 6 s).
# The clip plays from `in` at the beat start, runs to `out`, then holds that frame to the beat end.
BEATS = [
    {"id": "hook", "dur": 9.4, "chapter": "hook",
     "narration": "On Monday night, after Wall Street closed, Circle stock on Solana sold for forty-five dollars on one token, and fifty-eight on another.",
     "action": "Thumbnail frame: lockup, hook line, $45.25 vs $57.99, Seeker on the guardrail sheet"},
    {"id": "same", "dur": 6.0, "chapter": "hook",
     "narration": "Same company. Same ticker. Pick the wrong one, and you pay twenty-eight percent more.",
     "action": "Four CRCL mints as a ledger, CRCLON floods crimson, +28%"},
    {"id": "intro", "dur": 6.4, "chapter": "app", "phone": ("flow", 0.0, 4.3),
     "narration": "FairMark runs on the Solana Seeker, and shows you the real price before you swap.",
     "action": "Seeker rises with the live Home screen, CRCL spotlight"},
    {"id": "consensus", "dur": 8.4, "chapter": "app", "phone": ("flow", 4.3, 8.6),
     "narration": "Tap a stock. FairMark pulls fifty-nine trading venues from the CoinGecko API, and boils them down to one fair price.",
     "action": "Tap Reconcile & Swap, CRCL consensus: 59 venues, mark $45.29"},
    {"id": "collision", "dur": 8.6, "chapter": "app", "phone": ("flow", 8.6, 12.3),
     "narration": "Four issuers sell a token called C R C L. FairMark flags the clash, so you know which one you are buying.",
     "action": "Tap Details: 4 issuers use crcl"},
    {"id": "ranked", "dur": 11.4, "chapter": "app", "phone": ("flow", 12.1, 15.7),
     "narration": "Then it ranks every Solana token against that fair price. Number one sits within a tenth of a percent. Number two, from Ondo, is twenty-eight percent above it.",
     "action": "Scroll to ranked mints: #1 CRCLX -8.8 bps, #2 CRCLON +2803.3 bps"},
    {"id": "guardrail", "dur": 10.6, "chapter": "app", "phone": ("flow", 15.75, 23.6),
     "narration": "Tap the expensive one, and FairMark steps in. The overpay guardrail shows twenty-eight dollars of extra cost per hundred, and a sixty-eight percent price impact.",
     "action": "Tap CRCLON, Review Risk, guardrail sheet: ~$28.12 per $100, 67.58% impact"},
    {"id": "switch", "dur": 11.0, "chapter": "app", "phone": ("flow", 23.24, 30.0),
     "narration": "One tap switches to number one. Same fifty dollars, twenty-eight percent more shares, about fourteen dollars saved. Confirm hands the trade to Seed Vault to sign.",
     "action": "Tap Switch to #1: $50 -> 1.1050 CRCLX, +$14.06 saved"},
    {"id": "traps", "dur": 12.0, "chapter": "app", "phone": ("traps", 0.0, 7.4),
     "narration": "Some venues fake their volume, like a quarter million dollars traded on five thousand dollars of open interest. FairMark drops them from the price: nine for Circle that night.",
     "action": "Scroll to Traps Excluded (9): Helix $5101 OI vs $0.27M vol"},
    {"id": "proxy", "dur": 9.0, "chapter": "engine",
     "narration": "Under the hood, every CoinGecko call runs through our own server at fairmark dot trade. No API key ships inside the app.",
     "action": "Diagram: Seeker app -> fairmark.trade proxy -> CoinGecko API; key stays on the server"},
    {"id": "sources", "dur": 9.4, "chapter": "engine",
     "narration": "It reads tokenized stock markets, derivatives, on-chain prices, pool depth, and token safety: G T score, mint and freeze authority, and top holders.",
     "action": "Endpoints light up one by one"},
    {"id": "engine", "dur": 9.8, "chapter": "engine",
     "narration": "The engine weights each venue by open interest, trims the outliers, drops the traps, and ranks every Solana token by real cost after slippage.",
     "action": "Engine steps: OI weight, trimmed median, trap filter, mint ranking"},
    {"id": "share", "dur": 11.0, "chapter": "seeker", "phone": ("share", 0.0, 11.0),
     "narration": "And it lives on the phone. See a token address on X or Telegram? Share it to FairMark, and the ranked list opens.",
     "action": "Share a raw mint -> Share sheet -> FairMark -> NVDA ranked mints"},
    {"id": "markets", "dur": 6.4, "chapter": "seeker", "phone": ("markets", 2.9, 8.8),
     "narration": "Markets lists tokenized stocks, E T Fs and commodities, sorted by volume.",
     "action": "Markets tab, Stocks filter, scroll"},
    {"id": "pass", "dur": 10.4, "chapter": "seeker", "phone": ("seeker", 0.0, 10.4),
     "narration": "Connect with Seed Vault, and FairMark reads your dot S K R name, checks your Seeker Genesis Token, and hides your balances with one tap.",
     "action": "Seeker Pass: soona.skr, SGT verified, Hide masks balances"},
    {"id": "close", "dur": 6.5, "chapter": "close",
     "narration": "FairMark. See the real price, before you swap.",
     "action": "End card: F. lockup, See the real price., fairmark.trade, repo, Data by Coingecko API"},
]


def storyboard():
    t, beats = 0.0, []
    for b in BEATS:
        beats.append({"id": b["id"], "start": round(t, 3), "end": round(t + b["dur"], 3),
                      "action": b["action"], "narration": b["narration"]})
        t += b["dur"]
    return {
        "title": "FairMark judge's cut",
        "fps": 30,
        "size": [1920, 1080],
        "voice": {"preset": "elevenlabs", "voice": "Brian", "pronounce": {"FairMark": "Fair Mark"}},
        "beats": beats,
    }


if __name__ == "__main__":
    sb = storyboard()
    (HERE / "storyboard.json").write_text(json.dumps(sb, indent=2) + "\n")
    print(f"storyboard.json: {len(sb['beats'])} beats, {sb['beats'][-1]['end']:.1f} s")
