"""Generate the FairMark promo (v3) for three frames from one source.

    python3 launch-kit/video/shared/build.py

Writes landscape/ (1920x1080), vertical/ (1080x1920) and square/ (1080x1080): index.html,
compositions/*.html and assets/. Edit the copy, layouts and timings here, then run it again;
hand edits to the generated files are overwritten.

Every product shot is a store screenshot (publishing/assets/screenshots, the same NVDA weekend-gap
data as the dApp Store listing and the landing page) shown inside a Solana Seeker frame built from
the Seeker press render (shared/device/build_seeker_frame.py).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIDEO = HERE.parent

DURATION = 28.0
# Seeker frame: 1108 x 2276, display at (72, 64) 964 x 2145, radius 104 (see build_seeker_frame.py)
SS = 964 / 1200  # screenshot px -> device px

FORMATS = {
    "landscape": {"W": 1920, "H": 1080, "P": "s", "res": "landscape", "id": "fairmark-promo"},
    "vertical": {"W": 1080, "H": 1920, "P": "v", "res": "portrait", "id": "fairmark-promo-vertical"},
    "square": {"W": 1080, "H": 1080, "P": "q", "res": "square", "id": "fairmark-promo-square"},
}

# (number, name, start, duration). Music: ElevenLabs take, ~120 BPM, drives from the first beat,
# short break at 15.0 s, final impact at 24.0 s, tail to 28 s.
SCENES = [
    (1, "hook", 0.0, 2.5),
    (2, "ledger", 2.5, 3.5),
    (3, "traps", 6.0, 4.0),
    (4, "consensus", 10.0, 5.0),
    (5, "guardrail", 15.0, 5.5),
    (6, "seeker", 20.5, 3.5),
    (7, "endcard", 24.0, 4.0),
]

# Touch taps (global seconds): NVDAON card, Switch, Confirm, Seeker tab
TAPS = [15.5, 17.0, 18.5, 21.75]

F_MARK = (
    '<svg class="{c}" viewBox="0 0 256 256" aria-hidden="true">'
    '<path {pid}fill="#FFFFFF" d="M52 34H204L180 76H98V112H174L152 152H98V222H52V34Z"/>'
    '<circle {did}cx="178" cy="196" r="26" fill="#D4FF00"/></svg>'
)
GECKO = (
    '<svg class="{c}" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#FFE866"/>'
    '<path d="M16 54c1-13 5-25 13-32 7-6 18-5 22 1 3 5 1 11-5 14-5 2-10 2-13 5-2 3-3 8-4 13z" fill="#4BCC00"/>'
    '<path d="M29 22c-6 4-10 13-11 26l4 2c2-11 6-18 11-22 3-2 7-3 10-3-4-4-10-5-14-3z" fill="#35AF00"/>'
    '<circle cx="37" cy="27" r="4.2" fill="#FFFFFF"/><circle cx="38.2" cy="26.6" r="2.1" fill="#0D1217"/></svg>'
)

FONTS = """
        @font-face { font-family: "SpaceGrotesk"; src: url("assets/fonts/SpaceGrotesk-Bold.ttf") format("truetype"); font-weight: 700; }
        @font-face { font-family: "PlusJakartaSans"; src: url("assets/fonts/PlusJakartaSans-Regular.ttf") format("truetype"); font-weight: 400; }
        @font-face { font-family: "PlusJakartaSans"; src: url("assets/fonts/PlusJakartaSans-Medium.ttf") format("truetype"); font-weight: 500; }
        @font-face { font-family: "PlusJakartaSans"; src: url("assets/fonts/PlusJakartaSans-SemiBold.ttf") format("truetype"); font-weight: 600; }
        @font-face { font-family: "PlusJakartaSans"; src: url("assets/fonts/PlusJakartaSans-Bold.ttf") format("truetype"); font-weight: 700; }
        @font-face { font-family: "JetBrainsMono"; src: url("assets/fonts/JetBrainsMono-Medium.ttf") format("truetype"); font-weight: 500; }
        @font-face { font-family: "JetBrainsMono"; src: url("assets/fonts/JetBrainsMono-Bold.ttf") format("truetype"); font-weight: 700; }"""

JS_HELPERS = """
        const SS = 964 / 1200;
        // Device pose: put screenshot point (sx, sy) at frame point (fx, fy) at device scale k
        const pose = (k, sx, sy, fx, fy) => ({ scale: k, x: fx - k * (72 + sx * SS), y: fy - k * (64 + sy * SS) });
        const words = (sel) => gsap.utils.toArray(sel);"""


def px(v):
    return f"{v}px"


def style(d):
    out = []
    for k, v in d.items():
        k = k.replace("_", "-")
        if isinstance(v, (int, float)) and k not in ("opacity", "z-index", "line-height", "font-weight", "flex"):
            v = px(v)
        out.append(f"{k}: {v}")
    return "; ".join(out)


def base_css(P):
    return f"""{FONTS}
        #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "PlusJakartaSans", sans-serif; color: #ffffff; }}
        .{P}-abs {{ position: absolute; }}
        .{P}-h {{ font-family: "SpaceGrotesk", sans-serif; font-weight: 700; letter-spacing: -0.04em; line-height: 0.94; white-space: nowrap; }}
        .{P}-k {{ font-family: "JetBrainsMono", monospace; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; white-space: nowrap; }}
        .{P}-m {{ font-family: "JetBrainsMono", monospace; font-weight: 500; white-space: nowrap; }}
        .{P}-acid {{ color: #d4ff00; }}
        .{P}-red {{ color: #ff453a; }}
        .{P}-gray {{ color: #8e929b; }}
        .{P}-w {{ display: inline-block; }}
        .{P}-chip {{ display: inline-flex; align-items: center; gap: 0.6em; padding: 0.55em 1em; border: 2px solid #2a2a30; border-radius: 999px; background: #0e0e10; }}
        .{P}-dot {{ width: 0.55em; height: 0.55em; border-radius: 50%; background: #d4ff00; flex: none; }}
        .{P}-card {{ background: #141417; border: 2px solid #26262c; border-radius: 30px; padding: 30px 36px; }}
        .{P}-mast {{ position: absolute; left: 0; top: 0; width: 100%; background: linear-gradient(to bottom, #000000 0%, #000000 86%, rgba(0, 0, 0, 0) 100%); }}

        /* Solana Seeker: real frame from the press render, store screenshot under the glass */
        .{P}-dev {{ position: absolute; left: 0; top: 0; width: 1108px; height: 2276px; }}
        .{P}-glow {{ position: absolute; left: -420px; top: 200px; width: 1948px; height: 1900px; background: radial-gradient(closest-side, rgba(212, 255, 0, 0.16), rgba(212, 255, 0, 0)); }}
        .{P}-screen {{ position: absolute; left: 72px; top: 64px; width: 964px; height: 2145px; border-radius: 104px; overflow: hidden; background: #000000; }}
        .{P}-scr {{ position: absolute; left: 0; top: 0; width: 1200px; height: 2670px; transform: scale({SS:.6f}); transform-origin: 0 0; }}
        .{P}-shot {{ position: absolute; left: 0; top: 0; width: 1200px; height: 2670px; display: block; }}
        .{P}-frame {{ position: absolute; left: 0; top: 0; width: 1108px; height: 2276px; }}
        .{P}-cam {{ position: absolute; left: 543px; top: 99px; width: 26px; height: 26px; border-radius: 50%; background: #000000; box-shadow: inset 0 0 0 4px #12181b; }}
        .{P}-tap {{ position: absolute; width: 150px; height: 150px; margin: -75px 0 0 -75px; border-radius: 50%; background: rgba(255, 255, 255, 0.3); border: 4px solid rgba(255, 255, 255, 0.9); }}
        .{P}-rip {{ position: absolute; width: 150px; height: 150px; margin: -75px 0 0 -75px; border-radius: 50%; border: 4px solid rgba(255, 255, 255, 0.7); }}"""


def device(P, did, inner, beat):
    return f"""
        <div id="{did}" class="{P}-dev" data-layout-allow-overflow data-layout-allow-overlap data-beat="{beat}">
          <div class="{P}-glow" data-layout-ignore></div>
          <div class="{P}-screen">
            <div class="{P}-scr">{inner}
            </div>
          </div>
          <img class="{P}-frame" src="assets/images/seeker-frame.png" alt="" />
          <div class="{P}-cam"></div>
        </div>"""


def tap_markup(P, tid, sx, sy):
    return (f'\n              <div id="{tid}" class="{P}-tap" style="left: {sx}px; top: {sy}px"></div>'
            f'\n              <div id="{tid}-r" class="{P}-rip" style="left: {sx}px; top: {sy}px"></div>')


TAP_JS = """
        const tap = (id, t) => {
          tl.fromTo(id, { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, duration: 0.14, ease: "power2.out", immediateRender: false }, t - 0.14);
          tl.to(id, { scale: 0.82, duration: 0.07, ease: "power2.in" }, t);
          tl.fromTo(id + "-r", { opacity: 0.9, scale: 1 }, { opacity: 0, scale: 2.3, duration: 0.45, ease: "power2.out", immediateRender: false }, t);
          tl.to(id, { opacity: 0, duration: 0.22, ease: "power1.out" }, t + 0.1);
        };"""


def scene_file(P, num, name, W, H, css, body, script):
    cid = f"{P}{num}-{name}"
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>{base_css(P)}
{css}
      </style>

      <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">{body}
      </div>

      <script>{JS_HELPERS}
        const tl = gsap.timeline({{ paused: true }});
{script}
        window.__timelines["{cid}"] = tl;
      </script>
    </template>
  </body>
</html>
"""


def wspan(P, text, cls=""):
    """Split a line into word spans; words wrapped in [acid]..[/acid] or [red]..[/red] get colour."""
    out = []
    for w in text.split(" "):
        c = f"{P}-w"
        if w.startswith("[acid]"):
            w, c = w[6:], c + f" {P}-acid"
        elif w.startswith("[red]"):
            w, c = w[5:], c + f" {P}-red"
        out.append(f'<span class="{c} {cls}">{w}</span>')
    return " ".join(out)


def lines(P, rows, cls):
    return "".join(f"<div>{wspan(P, r, cls)}</div>" for r in rows)


# ---------------------------------------------------------------- layouts (frame px)
L = {
    "landscape": {
        "hook": {
            "brand": (120, 92, 36), "h1": (112, 196, 120, ["Stop overpaying", "for Solana [acid]stocks."]),
            "num": (112, 470, 172), "sub": (124, 670, 56), "src": (126, 752, 28),
            "p0": (0.72, 600, 1250, 1510, 809), "p1": (0.80, 600, 1250, 1500, 760),
        },
        "ledger": {
            "head": (116, 120, 96, ["Same ticker. Four Solana mints."]),
            "rows": (120, 296, 1680, 134), "row_mode": "wide",
            "loss": (120, 880, 84),
        },
        "traps": {
            "h": (112, 236, 128, ["Raw averages", "[red]lie."]), "card": (120, 572, 560),
            "pose": (0.90, 600, 1583, 1420, 560),
        },
        "consensus": {
            "k": (120, 262, 28), "h": (112, 330, 132, ["See the", "[acid]real [acid]price."]), "card": (120, 660, 560),
            "A": (0.95, 600, 820, 1420, 540), "B": (0.95, 600, 1180, 1420, 560), "C": (0.95, 600, 1910, 1420, 600),
        },
        "guardrail": {
            "k": (120, 262, 28), "hA": (112, 330, 112, ["Tap an", "illiquid mint."]),
            "hB": (112, 330, 112, ["One-tap switch", "to [acid]#1."]),
            "T": (0.95, 600, 483, 1420, 420), "G": (0.95, 600, 1340, 1420, 560), "E": (0.95, 600, 1960, 1420, 640),
            "pay": {"k": (120, 286, 44), "num": (96, 346, 400), "sub": (120, 776, 120)},
        },
        "seeker": {
            "h": (112, 318, 128, ["Built for", "[acid]Solana [acid]Seeker"]), "chips": (120, 628, 28, "row"),
            "dev": (0.47, 1210, 6),
        },
        "endcard": {"lock": (236, 200, 150), "tag": (500, 140), "pill": (704, 60), "row": (884, 34)},
    },
    "vertical": {
        # Text sits in the box every platform leaves clear (TikTok, Reels, Shorts):
        # x 120-888 and y 288-1248, and x <= 780 below y 840. The phone is picture, it may run under the UI.
        "hook": {
            "brand": (120, 300, 32), "h1": (120, 372, 88, ["Stop overpaying", "for Solana [acid]stocks."]),
            "num": (120, 576, 104), "sub": (126, 694, 40), "src": (126, 748, 28),
            "p0": (0.58, 600, 1250, 540, 1450), "p1": (0.62, 600, 1250, 540, 1477),
        },
        "ledger": {
            "head": (120, 312, 88, ["Same ticker.", "Four Solana mints."]),
            "rows": (120, 508, 660, 160), "row_mode": "stack",
            "loss": (120, 1166, 52),
        },
        "traps": {
            "mast": 700, "h": (120, 312, 112, ["Raw averages", "[red]lie."]), "line": (126, 552, 28),
            "pose": (0.82, 600, 1583, 540, 1090),
        },
        "consensus": {
            "mast": 664, "k": (120, 300, 28), "h": (120, 372, 112, ["See the", "[acid]real [acid]price."]),
            "card": (120, 312, 620), "card_swap": True,
            "A": (0.85, 600, 820, 540, 1170), "B": (0.85, 600, 1180, 540, 1170), "C": (0.85, 600, 1910, 540, 890),
        },
        "guardrail": {
            "mast": 610, "k": (120, 300, 28), "hA": (120, 372, 96, ["Tap an", "illiquid mint."]),
            "hB": (120, 372, 96, ["One-tap switch", "to [acid]#1."]),
            "T": (0.85, 600, 483, 540, 990), "G": (0.85, 600, 1340, 540, 1100), "E": (0.85, 600, 1960, 540, 1110),
            "pay": {"k": (120, 450, 38), "num": (120, 547, 220), "sub": (120, 840, 100)},
        },
        "seeker": {
            "h": (120, 312, 104, ["Built for", "[acid]Solana [acid]Seeker"]), "chips": (120, 542, 28, "stack"),
            "dev": (0.52, 252, 720),
        },
        "endcard": {"cx": 504, "lock": (380, 140, 96), "tag": (590, 104, ["See the", "[acid]real [acid]price."]),
                    "pill": (850, 46), "row": (1000, 28), "row_stack": True},
    },
    "square": {
        "hook": {
            "brand": (60, 54, 30), "no_chip": True, "h1": (56, 116, 76, ["Stop", "overpaying", "for Solana", "[acid]stocks."]),
            "num": (56, 442, 112), "sub": (62, 566, 36), "src": (62, 620, 28, ["NVDAON +2755.5 bps", "vs global consensus"]),
            "p0": (0.50, 600, 1250, 817, 574), "p1": (0.56, 600, 1250, 817, 560),
        },
        "ledger": {
            "head": (56, 60, 72, ["Same ticker.", "Four Solana mints."]),
            "rows": (60, 248, 960, 150), "row_mode": "stack_s",
            "loss": (60, 888, 56),
        },
        "traps": {
            "h": (56, 76, 88, ["Raw", "averages", "[red]lie."]), "card": (60, 380, 420),
            "pose": (0.52, 600, 1583, 792, 560),
        },
        "consensus": {
            "k": (60, 76, 28), "h": (56, 134, 88, ["See the", "[acid]real", "[acid]price."]), "card": (60, 428, 420),
            "A": (0.50, 600, 820, 790, 470), "B": (0.50, 600, 1180, 790, 500), "C": (0.50, 600, 1910, 790, 560), "plain_k": True,
        },
        "guardrail": {
            "k": (60, 76, 28), "hA": (56, 134, 80, ["Tap an", "illiquid", "mint."]),
            "hB": (56, 134, 80, ["One-tap", "switch", "to [acid]#1."]),
            "T": (0.50, 600, 483, 790, 300), "G": (0.50, 600, 1340, 790, 560), "E": (0.50, 600, 1960, 790, 660), "plain_k": True,
            "pay": {"k": (60, 320, 30), "num": (46, 372, 250), "sub": (60, 660, 96)},
        },
        "seeker": {
            "h": (56, 104, 84, ["Built for", "[acid]Solana", "[acid]Seeker"]), "chips": (60, 384, 28, "stack"),
            "dev": (0.40, 624, 66),
        },
        "endcard": {"lock": (200, 120, 92), "tag": (400, 92), "pill": (564, 44), "row": (734, 28)},
    },
}

LEDGER_ROWS = [
    ("#1", "NVDAX", "xStocks", "$134.06", "+5.6 bps"),
    ("#2", "NVDA", "Backpack", "$134.47", "+36.9 bps"),
    ("#3", "NVDA", "Securitize", "$138.64", "+348.0 bps"),
    ("#4", "NVDAON", "Ondo Finance", "$170.90", "+2755.5 bps"),
]


def pose_js(p):
    return f"pose({p[0]}, {p[1]}, {p[2]}, {p[3]}, {p[4]})"


# ---------------------------------------------------------------- scenes
def s_hook(F, P, lay):
    W, H = F["W"], F["H"]
    bx, by, bs = lay["brand"]
    hx, hy, hs, hl = lay["h1"]
    nx, ny, ns = lay["num"]
    sx_, sy_, ssz = lay["sub"]
    src = lay["src"]
    src_lines = src[3] if len(src) > 3 else ["NVDAON +2755.5 bps vs global consensus"]
    css = f"""
        #{P}1-brand {{ left: {bx}px; top: {by}px; display: flex; align-items: center; gap: 22px; font-size: {bs}px; }}
        #{P}1-brand .{P}-mk {{ width: 1.5em; height: 1.5em; }}
        #{P}1-word {{ font-family: "SpaceGrotesk", sans-serif; font-weight: 700; letter-spacing: 0.14em; }}
        #{P}1-seeker {{ font-size: 28px; color: #c9ccd2; }}
        #{P}1-h1 {{ left: {hx}px; top: {hy}px; font-size: {hs}px; }}
        #{P}1-num {{ left: {nx}px; top: {ny}px; font-size: {ns}px; color: #ff453a; letter-spacing: -0.05em; }}
        #{P}1-sub {{ left: {sx_}px; top: {sy_}px; font-size: {ssz}px; letter-spacing: -0.03em; }}
        #{P}1-src {{ left: {src[0]}px; top: {src[1]}px; font-size: {src[2]}px; line-height: 1.35; color: #8e929b; }}
        #{P}1-ring {{ position: absolute; left: 78px; top: 1210px; width: 560px; height: 92px; border: 7px solid #ff453a; border-radius: 46px; }}
        #{P}1-pulse {{ position: absolute; left: 990px; top: 1066px; width: 64px; height: 64px; border-radius: 50%; border: 6px solid #ff453a; }}"""
    inner = f"""
              <img class="{P}-shot" src="assets/images/shot-consensus.png" alt="FairMark NVDA consensus screen on Solana Seeker" />
              <div id="{P}1-ring"></div>
              <div id="{P}1-pulse"></div>"""
    body = f"""{device(P, f"{P}1-dev", inner, "thumbnail")}
        <div id="{P}1-brand" class="{P}-abs">{F_MARK.format(c=f"{P}-mk", pid="", did="")}<span id="{P}1-word">FAIRMARK</span>
{"" if lay.get("no_chip") else f'<span id="{P}1-seeker" class="{P}-k {P}-chip"><span class="{P}-dot"></span>Solana Seeker</span>'}</div>
        <div id="{P}1-h1" class="{P}-abs {P}-h">{lines(P, hl, f"{P}1-hw")}</div>
        <div id="{P}1-num" class="{P}-abs {P}-h">+$27.50</div>
        <div id="{P}1-sub" class="{P}-abs {P}-h">extra cost per $100</div>
        <div id="{P}1-src" class="{P}-abs {P}-m">{"".join(f"<div>{s}</div>" for s in src_lines)}</div>"""
    script = f"""
        // Frame 0 is the thumbnail: everything is already on screen. The camera moves from the first frame.
        const p0 = {pose_js(lay["p0"])}, p1 = {pose_js(lay["p1"])};
        gsap.set("#{P}1-dev", {{ transformOrigin: "0 0", ...p0 }});
        gsap.set("#{P}1-num", {{ transformOrigin: "0% 60%" }});
        gsap.set("#{P}1-ring, #{P}1-pulse", {{ transformOrigin: "50% 50%" }});
        tl.to("#{P}1-dev", {{ ...p1, duration: 2.5, ease: "power1.out" }}, 0);
        // Beat accents (music kicks on the half seconds)
        [0.5, 1.5].forEach((t) => {{
          tl.to("#{P}1-ring", {{ scale: 1.06, duration: 0.08, ease: "power2.out" }}, t);
          tl.to("#{P}1-ring", {{ scale: 1, duration: 0.3, ease: "power2.out" }}, t + 0.08);
        }});
        [0.0, 1.0, 2.0].forEach((t) => {{
          tl.fromTo("#{P}1-pulse", {{ scale: 1, opacity: 1 }}, {{ scale: 2.6, opacity: 0, duration: 0.6, ease: "power2.out", immediateRender: false }}, t);
        }});
        tl.to("#{P}1-num", {{ scale: 1.07, duration: 0.08, ease: "power2.out" }}, 1.0);
        tl.to("#{P}1-num", {{ scale: 1, duration: 0.35, ease: "expo.out" }}, 1.08);"""
    return css, body, script


def s_ledger(F, P, lay):
    hx, hy, hs, hl = lay["head"]
    rx, ry, rw, rh = lay["rows"]
    mode = lay["row_mode"]
    lx, ly, ls = lay["loss"]
    if mode == "wide":
        rowcss = f"""
        .{P}2-rank {{ left: 0; top: 52px; font-size: 30px; }}
        .{P}2-sym {{ left: 96px; top: 30px; font-size: 68px; }}
        .{P}2-iss {{ left: 470px; top: 50px; font-size: 38px; color: #8e929b; }}
        .{P}2-price {{ right: 330px; top: 36px; font-size: 62px; font-weight: 700; }}
        .{P}2-bps {{ right: 0; top: 50px; font-size: 40px; font-weight: 700; color: #8e929b; }}"""
    elif mode == "stack":
        rowcss = f"""
        .{P}2-rank {{ left: 0; top: 40px; font-size: 30px; }}
        .{P}2-sym {{ left: 72px; top: 20px; font-size: 68px; }}
        .{P}2-iss {{ left: 72px; top: 100px; font-size: 36px; color: #8e929b; }}
        .{P}2-price {{ right: 0; top: 22px; font-size: 58px; font-weight: 700; }}
        .{P}2-bps {{ right: 0; top: 100px; font-size: 36px; font-weight: 700; color: #8e929b; }}"""
    else:
        rowcss = f"""
        .{P}2-rank {{ left: 0; top: 34px; font-size: 28px; }}
        .{P}2-sym {{ left: 64px; top: 14px; font-size: 64px; }}
        .{P}2-iss {{ left: 64px; top: 92px; font-size: 32px; color: #8e929b; }}
        .{P}2-price {{ right: 0; top: 16px; font-size: 56px; font-weight: 700; }}
        .{P}2-bps {{ right: 0; top: 94px; font-size: 32px; font-weight: 700; color: #8e929b; }}"""
    css = f"""
        #{P}2-head {{ left: {hx}px; top: {hy}px; font-size: {hs}px; }}
        .{P}2-row {{ position: absolute; left: {rx}px; width: {rw}px; height: {rh}px; border-top: 2px solid #242429; }}
        .{P}2-row > div {{ position: absolute; white-space: nowrap; }}
        .{P}2-rank {{ font-family: "JetBrainsMono", monospace; font-weight: 500; color: #8e929b; }}
        .{P}2-sym {{ font-family: "SpaceGrotesk", sans-serif; font-weight: 700; letter-spacing: -0.03em; }}
        .{P}2-price, .{P}2-bps {{ font-family: "JetBrainsMono", monospace; letter-spacing: -0.02em; }}{rowcss}
        #{P}2-row-1 .{P}2-bps {{ color: #d4ff00; }}
        #{P}2-row-4 {{ border-bottom: 2px solid #242429; }}
        #{P}2-fill {{ position: absolute; left: -{rx}px; top: 0; width: {F["W"]}px; height: 100%; background: #ff453a; }}
        #{P}2-loss {{ left: {lx}px; top: {ly}px; font-size: {ls}px; letter-spacing: -0.03em; }}"""
    rows = []
    for i, (rk, sym, iss, price, bps) in enumerate(LEDGER_ROWS, 1):
        fill = f'<div id="{P}2-fill"></div>' if i == 4 else ""
        r4 = f" {P}2-r4" if i == 4 else ""
        rows.append(f"""
          <div id="{P}2-row-{i}" class="{P}2-row" style="top: {ry + (i - 1) * rh}px">{fill}
            <div class="{P}2-rank{r4}">{rk}</div><div class="{P}2-sym{r4}">{sym}</div><div class="{P}2-iss{r4}">{iss}</div>
            <div class="{P}2-price{r4}">{price}</div><div class="{P}2-bps{r4}">{bps}</div>
          </div>""")
    body = f"""
        <div id="{P}2-ledger" class="{P}-abs" style="inset: 0" data-beat="four-mints">
          <div id="{P}2-head" class="{P}-abs {P}-h">{lines(P, hl, f"{P}2-hw")}</div>{"".join(rows)}
          <div id="{P}2-loss" class="{P}-abs {P}-h">{wspan(P, "[red]$27.50 extra cost per $100", f"{P}2-lw")}</div>
        </div>"""
    script = f"""
        gsap.set(".{P}2-hw", {{ opacity: 0, y: 30 }});
        gsap.set(".{P}2-row", {{ opacity: 0, x: 160 }});
        gsap.set("#{P}2-fill", {{ scaleX: 0, transformOrigin: "0% 50%" }});
        gsap.set(".{P}2-lw", {{ opacity: 0, filter: "blur(10px)" }});
        tl.to(".{P}2-hw", {{ opacity: 1, y: 0, duration: 0.18, ease: "power3.out", stagger: 0.05 }}, 0);
        [0.25, 0.5, 0.75, 1.0].forEach((t, i) => tl.to("#{P}2-row-" + (i + 1), {{ opacity: 1, x: 0, duration: 0.28, ease: "expo.out" }}, t));
        // The trap: NVDAON floods crimson on the beat (4.0 s)
        tl.to("#{P}2-fill", {{ scaleX: 1, duration: 0.2, ease: "power3.out" }}, 1.5);
        tl.to(".{P}2-r4", {{ color: "#000000", duration: 0.1, ease: "none" }}, 1.52);
        tl.to("#{P}2-row-1, #{P}2-row-2, #{P}2-row-3, #{P}2-head", {{ opacity: 0.28, duration: 0.2, ease: "power2.out" }}, 1.5);
        tl.to(".{P}2-lw", {{ opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power4.out", stagger: 0.06 }}, 1.75);
        // Out: the list leaves up, the phone comes up from below in the next shot
        tl.to("#{P}2-ledger", {{ y: -{int(F["H"] * 0.4)}, opacity: 0, duration: 0.2, ease: "power3.in" }}, 3.3);"""
    return css, body, script


def card_html(P, cid, kicker, big, small, sub, kcls, subcls):
    return f"""
        <div id="{cid}" class="{P}-abs {P}-card">
          <div class="{P}-k {kcls} {cid}-k">{kicker}</div>
          <div class="{P}-h {cid}-big">{big}<span class="{cid}-small">{small}</span></div>
          <div class="{P}-m {subcls} {cid}-sub">{sub}</div>
        </div>"""


def card_css(cid, x, y, w, scale=1.0):
    return f"""
        #{cid} {{ left: {x}px; top: {y}px; width: {w}px; }}
        .{cid}-k {{ font-size: 28px; }}
        .{cid}-big {{ font-size: {round(96 * scale)}px; margin: 14px 0 10px; letter-spacing: -0.04em; }}
        .{cid}-small {{ font-size: 0.42em; letter-spacing: -0.02em; margin-left: 0.25em; color: #ffffff; }}
        .{cid}-sub {{ font-size: 28px; line-height: 1.3; white-space: normal; }}"""


def s_traps(F, P, lay):
    hx, hy, hs, hl = lay["h"]
    css = f"""
        #{P}3-h {{ left: {hx}px; top: {hy}px; font-size: {hs}px; }}
        .{P}3-dim {{ position: absolute; left: 0; width: 1200px; background: #000000; }}
        .{P}3-strike {{ position: absolute; left: 54px; width: 1092px; height: 7px; background: #ff453a; }}
        .{P}3-box {{ position: absolute; left: 38px; width: 452px; height: 58px; border: 5px solid #ff453a; border-radius: 12px; }}"""
    extra = ""
    if "card" in lay:
        cx, cy, cw = lay["card"]
        css += card_css(f"{P}3-card", cx, cy, cw, 1.0 if F["W"] > 1080 else 0.85)
        extra = card_html(P, f"{P}3-card", "Fake-OI shield", "69", "venues", "6 wash-vol traps blocked", f"{P}-red", f"{P}-red")
    if "line" in lay:
        lx, ly, ls = lay["line"]
        css += f"""
        #{P}3-line {{ left: {lx}px; top: {ly}px; font-size: {ls}px; }}"""
        extra = f'\n        <div id="{P}3-line" class="{P}-abs {P}-k {P}-red">Fake-OI shield · 6 traps blocked</div>'
    mast = ""
    if "mast" in lay:
        css += f"""
        #{P}3-mast {{ height: {lay["mast"]}px; }}"""
        mast = f'\n        <div id="{P}3-mast" class="{P}-mast" data-layout-ignore></div>'
    dims = [(1036, 177), (1214, 183), (1398, 182), (1581, 183), (1765, 183), (1949, 183)]
    strikes = [1087, 1270, 1454, 1638, 1822, 2006]
    inner = '\n              <img class="{P}-shot" src="assets/images/shot-traps.png" alt="FairMark Traps Excluded list on Solana Seeker" />'.format(P=P)
    inner += "".join(f'\n              <div id="{P}3-dim-{i}" class="{P}3-dim" style="top: {t}px; height: {h}px"></div>' for i, (t, h) in enumerate(dims, 1))
    inner += "".join(f'\n              <div id="{P}3-strike-{i}" class="{P}3-strike" style="top: {t}px"></div>' for i, t in enumerate(strikes, 1))
    inner += f'\n              <div id="{P}3-box-1" class="{P}3-box" style="top: 1110px"></div>\n              <div id="{P}3-box-2" class="{P}3-box" style="top: 1293px"></div>'
    body = f"""{device(P, f"{P}3-dev", inner, "traps-excluded")}{mast}
        <div id="{P}3-h" class="{P}-abs {P}-h">{lines(P, hl, f"{P}3-hw")}</div>{extra}"""
    card_sel = f"#{P}3-card" if "card" in lay else f"#{P}3-line"
    script = f"""
        const pz = {pose_js(lay["pose"])};
        gsap.set("#{P}3-dev", {{ transformOrigin: "0 0", ...pz, y: pz.y + {int(F["H"] * 0.9)} }});
        gsap.set(".{P}3-dim", {{ opacity: 0 }});
        gsap.set(".{P}3-strike", {{ scaleX: 0, transformOrigin: "0% 50%" }});
        gsap.set(".{P}3-box", {{ clipPath: "inset(0% 100% 0% 0%)" }});
        gsap.set(".{P}3-hw", {{ opacity: 0, y: 30 }});
        gsap.set("{card_sel}", {{ opacity: 0, y: 24 }});
        // The phone comes up from below, continuing the ledger's exit
        tl.to("#{P}3-dev", {{ y: pz.y, duration: 0.42, ease: "expo.out" }}, 0);
        tl.to(".{P}3-hw", {{ opacity: 1, y: 0, duration: 0.18, ease: "power3.out", stagger: 0.12 }}, 0.1);
        // Evidence: box the two wash-volume lines, then strike all six venues on the half beats
        tl.to("#{P}3-box-1", {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.22, ease: "power3.out" }}, 0.75);
        tl.to("#{P}3-box-2", {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.22, ease: "power3.out" }}, 1.0);
        [1, 2, 3, 4, 5, 6].forEach((n, i) => {{
          const t = 1.25 + i * 0.25;
          tl.to("#{P}3-strike-" + n, {{ scaleX: 1, duration: 0.18, ease: "power3.out" }}, t);
          tl.to("#{P}3-dim-" + n, {{ opacity: 0.55, duration: 0.18, ease: "power2.out" }}, t + 0.03);
        }});
        tl.to("{card_sel}", {{ opacity: 1, y: 0, duration: 0.26, ease: "expo.out" }}, 2.25);
        // Push in through the list into the next screen
        tl.to("#{P}3-dev", {{ scale: pz.scale * 1.22, x: pz.x - {int(F["W"] * 0.06)}, y: pz.y - {int(F["H"] * 0.18)}, duration: 0.2, ease: "power3.in" }}, 3.8);"""
    return css, body, script


def s_consensus(F, P, lay):
    kx, ky, ks = lay["k"]
    hx, hy, hs, hl = lay["h"]
    cx, cy, cw = lay["card"]
    css = f"""
        #{P}4-k {{ left: {kx}px; top: {ky}px; font-size: {ks}px; }}
        #{P}4-h {{ left: {hx}px; top: {hy}px; font-size: {hs}px; }}
        .{P}4-mask {{ position: absolute; background: #141417; }}
        #{P}4-ring {{ position: absolute; left: 46px; top: 1631px; width: 1108px; height: 556px; border: 9px solid #d4ff00; border-radius: 62px; }}"""
    css += card_css(f"{P}4-card", cx, cy, cw, 1.0 if F["W"] > 1080 else 0.85)
    mast = ""
    if "mast" in lay:
        css += f"""
        #{P}4-mast {{ height: {lay["mast"]}px; }}"""
        mast = f'\n        <div id="{P}4-mast" class="{P}-mast" data-layout-ignore></div>'
    masks = [("chart", 676, 546, 436, 146), ("ruler", 95, 1062, 1012, 72), ("leg1", 95, 1148, 700, 62),
             ("leg2", 95, 1222, 560, 64), ("pool", 95, 2120, 1012, 24)]
    inner = f'\n              <img class="{P}-shot" src="assets/images/shot-consensus.png" alt="FairMark NVDA global consensus mark on Solana Seeker" />'
    inner += "".join(f'\n              <div id="{P}4-mask-{n}" class="{P}4-mask" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px"></div>' for n, x, y, w, h in masks)
    inner += f'\n              <div id="{P}4-ring"></div>'
    body = f"""{device(P, f"{P}4-dev", inner, "consensus-mark")}{mast}
        <div id="{P}4-k" class="{P}-abs {P}-k {"" if lay.get("plain_k") else P + "-chip"} {P}-acid"><span class="{P}-dot"></span>Global consensus mark</div>
        <div id="{P}4-h" class="{P}-abs {P}-h">{lines(P, hl, f"{P}4-hw")}</div>{card_html(P, f"{P}4-card", "Live spread saved", '<span class="' + P + '-acid">$27.50</span>', "", "per $100 vs worst mint", f"{P}-acid", f"{P}-gray")}"""
    script = f"""
        const pA = {pose_js(lay["A"])}, pB = {pose_js(lay["B"])}, pC = {pose_js(lay["C"])};
        gsap.set("#{P}4-dev", {{ transformOrigin: "0 0", ...pA, scale: pA.scale * 1.14, x: pA.x - {int(F["W"] * 0.05)}, y: pA.y - {int(F["H"] * 0.08)} }});
        gsap.set(".{P}4-mask", {{ transformOrigin: "100% 50%", scaleX: 1 }});
        gsap.set("#{P}4-ring", {{ clipPath: "inset(0% 100% 0% 0%)" }});
        gsap.set("#{P}4-k", {{ opacity: 0, y: 16 }});
        gsap.set(".{P}4-hw", {{ opacity: 0, y: 30 }});
        gsap.set("#{P}4-card", {{ opacity: 0, y: 24 }});
        // Arrive slightly large on the hero card, settle
        tl.to("#{P}4-dev", {{ ...pA, duration: 0.45, ease: "expo.out" }}, 0);
        tl.to("#{P}4-k", {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, 0.1);
        tl.to(".{P}4-hw", {{ opacity: 1, y: 0, duration: 0.18, ease: "power3.out", stagger: 0.1 }}, 0.2);
        tl.to("#{P}4-mask-chart", {{ scaleX: 0, duration: 0.7, ease: "power2.inOut" }}, 0.2);
        // Price spectrum: mark, best mint, then the outlier at the far end
        tl.to("#{P}4-dev", {{ ...pB, duration: 0.45, ease: "power2.inOut" }}, 1.0);
        tl.to("#{P}4-mask-ruler", {{ scaleX: 0, duration: 0.6, ease: "power2.inOut" }}, 1.25);
        tl.to("#{P}4-mask-leg1", {{ scaleX: 0, duration: 0.26, ease: "power3.out" }}, 1.75);
        tl.to("#{P}4-mask-leg2", {{ scaleX: 0, duration: 0.14, ease: "power3.out" }}, 2.0);
        // The #1 mint lands on the downbeat (12.5 s)
        tl.to("#{P}4-dev", {{ ...pC, duration: 0.45, ease: "power3.inOut" }}, 2.05);
        tl.to("#{P}4-ring", {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.3, ease: "power3.out" }}, 2.5);
        tl.to("#{P}4-mask-pool", {{ scaleX: 0, duration: 0.6, ease: "power2.out" }}, 2.6);
        {'tl.to("#' + P + '4-k, .' + P + '4-hw", { opacity: 0, y: -24, duration: 0.2, ease: "power2.in" }, 2.5);' if lay.get("card_swap") else ""}
        tl.to("#{P}4-card", {{ opacity: 1, y: 0, duration: 0.26, ease: "expo.out" }}, 2.75);
        tl.to("#{P}4-dev", {{ scale: pC.scale * 1.03, x: pC.x - {int(F["W"] * 0.008)}, duration: 2.0, ease: "none" }}, 3.0);"""
    return css, body, script


SHEET_CSS = """
        #{P}5-scrim {{ position: absolute; left: 0; top: 0; width: 1200px; height: 2670px; background: #000000; }}
        /* Trade sheet, Overpay Guardrail state. Sizes are the app's dp x3 (trade-sheet.tsx); no screenshot of this state exists. */
        #{P}5-sheet {{ position: absolute; left: 0; top: 890px; width: 1200px; height: 1780px; background: #141417; border-top: 3px solid rgba(255, 255, 255, 0.15); border-radius: 72px 72px 0 0; }}
        #{P}5-handle {{ position: absolute; left: 540px; top: 27px; width: 120px; height: 12px; border-radius: 6px; background: rgba(255, 255, 255, 0.15); }}
        .{P}5-crop {{ position: absolute; background-image: url("assets/images/shot-execution.png"); background-size: 1200px 2670px; background-repeat: no-repeat; }}
        #{P}5-avatar {{ left: 52px; top: 93px; width: 108px; height: 108px; border-radius: 50%; background-position: -52px -983px; }}
        #{P}5-controls {{ left: 770px; top: 95px; width: 380px; height: 110px; background-position: -770px -985px; }}
        #{P}5-chips {{ left: 40px; top: 663px; width: 1120px; height: 120px; background-position: -40px -1136px; }}
        #{P}5-title {{ position: absolute; left: 192px; top: 92px; font-family: "SpaceGrotesk", sans-serif; font-weight: 700; font-size: 50px; letter-spacing: -0.01em; white-space: nowrap; }}
        #{P}5-addr {{ position: absolute; left: 192px; top: 164px; font-family: "JetBrainsMono", monospace; font-weight: 500; font-size: 33px; color: #5a5e66; white-space: nowrap; }}
        #{P}5-guard {{ position: absolute; left: 54px; top: 253px; width: 1092px; background: rgba(255, 69, 58, 0.14); border: 2px solid rgba(255, 69, 58, 0.34); border-radius: 54px; padding: 39px; display: flex; flex-direction: column; gap: 24px; }}
        #{P}5-guard-title {{ font-family: "JetBrainsMono", monospace; font-weight: 700; font-size: 30px; letter-spacing: 1.5px; color: #ff453a; }}
        #{P}5-guard-body {{ font-weight: 400; font-size: 36px; line-height: 51px; }}
        #{P}5-switch {{ background: #d4ff00; border-radius: 999px; padding: 30px 0; text-align: center; font-weight: 700; font-size: 36px; color: #0a0d00; }}
        #{P}5-fade {{ position: absolute; left: 0; top: 800px; width: 1200px; height: 980px; background: linear-gradient(to bottom, rgba(20, 20, 23, 0) 0%, #141417 40%); }}
        #{P}5-save-ring {{ position: absolute; left: 70px; top: 1982px; width: 1060px; height: 104px; border: 8px solid #d4ff00; border-radius: 30px; }}"""


def s_guardrail(F, P, lay):
    W, H = F["W"], F["H"]
    kx, ky, ks = lay["k"]
    ax, ay, as_, al = lay["hA"]
    bx, by, bs, bl = lay["hB"]
    pay = lay["pay"]
    css = SHEET_CSS.format(P=P) + f"""
        #{P}5-k {{ left: {kx}px; top: {ky}px; font-size: {ks}px; }}
        #{P}5-hA {{ left: {ax}px; top: {ay}px; font-size: {as_}px; }}
        #{P}5-hB {{ left: {bx}px; top: {by}px; font-size: {bs}px; }}
        #{P}5-flood {{ position: absolute; left: 0; top: 0; width: 100px; height: 100px; background: #ffffff; }}
        #{P}5-pay {{ position: absolute; inset: 0; background: #ffffff; color: #000000; }}
        #{P}5-pay-k {{ left: {pay["k"][0]}px; top: {pay["k"][1]}px; font-size: {pay["k"][2]}px; }}
        #{P}5-pay-num {{ left: {pay["num"][0]}px; top: {pay["num"][1]}px; font-size: {pay["num"][2]}px; letter-spacing: -0.05em; }}
        #{P}5-pay-sub {{ left: {pay["sub"][0]}px; top: {pay["sub"][1]}px; font-size: {pay["sub"][2]}px; letter-spacing: -0.03em; }}
        #{P}5-shutter {{ position: absolute; inset: 0; background: #000000; }}"""
    mast = ""
    if "mast" in lay:
        css += f"""
        #{P}5-mast {{ height: {lay["mast"]}px; }}"""
        mast = f'\n        <div id="{P}5-mast" class="{P}-mast" data-layout-ignore></div>'
    inner = f"""
              <div id="{P}5-layer-a" class="{P}-abs" style="left: 0; top: 0; width: 1200px; height: 2670px">
                <img class="{P}-shot" src="assets/images/shot-traps.png" alt="FairMark NVDA mint list with #4 NVDAON on Solana Seeker" />
                <div id="{P}5-scrim"></div>
                <div id="{P}5-sheet" data-beat="overpay-guardrail">
                  <div id="{P}5-handle"></div>
                  <div id="{P}5-avatar" class="{P}5-crop"></div>
                  <div id="{P}5-title">NVDAON · Ondo Finance</div>
                  <div id="{P}5-addr">gEGtLTPN…n2ondo</div>
                  <div id="{P}5-controls" class="{P}5-crop"></div>
                  <div id="{P}5-guard">
                    <div id="{P}5-guard-title">OVERPRICED / THIN MINT GUARDRAIL</div>
                    <div id="{P}5-guard-body">Ondo Finance NVDAON trades +2755.5 bps vs global consensus (~$27.50 extra cost per $100).</div>
                    <div id="{P}5-switch">Switch to #1 NVDAX (+5.6 bps)</div>
                  </div>
                  <div id="{P}5-chips" class="{P}5-crop"></div>
                  <div id="{P}5-fade"></div>
                </div>
              </div>
              <div id="{P}5-layer-b" class="{P}-abs" style="left: 0; top: 0; width: 1200px; height: 2670px" data-beat="verified-quote">
                <img class="{P}-shot" src="assets/images/shot-execution.png" alt="FairMark NVDAX trade sheet with Jupiter quote on Solana Seeker" />
                <div id="{P}5-save-ring"></div>
              </div>{tap_markup(P, f"{P}5-t1", 600, 483)}{tap_markup(P, f"{P}5-t2", 600, 1423)}{tap_markup(P, f"{P}5-t3", 600, 2224)}"""
    body = f"""{device(P, f"{P}5-dev", inner, "wrong-mint")}{mast}
        <div id="{P}5-k" class="{P}-abs {P}-k {"" if lay.get("plain_k") else P + "-chip"} {P}-red"><span class="{P}-dot" style="background: #ff453a"></span>Overpay guardrail</div>
        <div id="{P}5-hA" class="{P}-abs {P}-h">{lines(P, al, f"{P}5-aw")}</div>
        <div id="{P}5-hB" class="{P}-abs {P}-h">{lines(P, bl, f"{P}5-bw")}</div>
        <div id="{P}5-flood" data-layout-ignore></div>
        <div id="{P}5-pay" data-beat="savings-13-75">
          <div id="{P}5-pay-k" class="{P}-abs {P}-k">Est. savings vs worst mint</div>
          <div id="{P}5-pay-num" class="{P}-abs {P}-h">+$13.75</div>
          <div id="{P}5-pay-sub" class="{P}-abs {P}-h">{wspan(P, "on a $50 swap", f"{P}5-pw")}</div>
        </div>
        <div id="{P}5-shutter" data-layout-ignore></div>"""
    script = f"""{TAP_JS}
        const pT = {pose_js(lay["T"])}, pG = {pose_js(lay["G"])}, pE = {pose_js(lay["E"])};
        gsap.set("#{P}5-dev", {{ transformOrigin: "0 0", ...pT }});
        gsap.set("#{P}5-scrim", {{ opacity: 0 }});
        gsap.set("#{P}5-sheet", {{ y: 1780 }});
        gsap.set("#{P}5-guard", {{ opacity: 0, scale: 1.06, transformOrigin: "50% 50%" }});
        gsap.set("#{P}5-layer-b", {{ opacity: 0 }});
        gsap.set("#{P}5-save-ring", {{ clipPath: "inset(0% 100% 0% 0%)" }});
        gsap.set(".{P}-tap, .{P}-rip", {{ opacity: 0 }});
        gsap.set(".{P}5-aw", {{ opacity: 0, y: 30 }});
        gsap.set("#{P}5-hB", {{ opacity: 0 }});
        gsap.set(".{P}5-bw", {{ opacity: 0, y: 30 }});
        gsap.set("#{P}5-k", {{ opacity: 0, y: 16 }});
        // Flood starts as the Confirm button where the camera holds it (pose E)
        const bx = pE.x + pE.scale * (72 + 54 * SS), by = pE.y + pE.scale * (64 + 2149 * SS);
        const bw = pE.scale * 1092 * SS, bh = pE.scale * 151 * SS;
        const far = Math.max(Math.hypot(bx + bw / 2, by + bh / 2), Math.hypot({W} - bx - bw / 2, by + bh / 2),
          Math.hypot(bx + bw / 2, {H} - by - bh / 2), Math.hypot({W} - bx - bw / 2, {H} - by - bh / 2));
        gsap.set("#{P}5-flood", {{ x: bx, y: by, width: bw, height: bh, borderRadius: bh / 2, opacity: 0, transformOrigin: "50% 50%" }});
        gsap.set("#{P}5-pay", {{ opacity: 0 }});
        gsap.set("#{P}5-pay-num", {{ scale: 1.3, filter: "blur(28px)", transformOrigin: "0% 50%" }});
        gsap.set("#{P}5-pay-k", {{ opacity: 0 }});
        gsap.set(".{P}5-pw", {{ opacity: 0, filter: "blur(10px)" }});
        gsap.set("#{P}5-shutter", {{ y: {H} }});

        tl.to("#{P}5-k", {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, 0.05);
        tl.to(".{P}5-aw", {{ opacity: 1, y: 0, duration: 0.18, ease: "power3.out", stagger: 0.08 }}, 0.1);
        // Tap the wrong mint (15.5 s); the sheet rises with the guardrail
        tap("#{P}5-t1", 0.5);
        tl.to("#{P}5-scrim", {{ opacity: 0.84, duration: 0.25, ease: "power2.out" }}, 0.58);
        tl.to("#{P}5-sheet", {{ y: 0, duration: 0.45, ease: "expo.out" }}, 0.6);
        tl.to("#{P}5-dev", {{ ...pG, duration: 0.5, ease: "power2.inOut" }}, 0.6);
        tl.to("#{P}5-guard", {{ opacity: 1, scale: 1, duration: 0.24, ease: "expo.out" }}, 1.1);
        // One-tap switch to #1 (17.0 s): the real NVDAX sheet replaces it in place
        tl.to("#{P}5-hA", {{ opacity: 0, y: -20, duration: 0.15, ease: "power2.in" }}, 1.8);
        tl.set("#{P}5-hB", {{ opacity: 1 }}, 1.94);
        tl.to(".{P}5-bw", {{ opacity: 1, y: 0, duration: 0.18, ease: "power3.out", stagger: 0.08 }}, 1.95);
        tap("#{P}5-t2", 2.0);
        tl.to("#{P}5-switch", {{ scale: 0.97, duration: 0.07, ease: "power2.in" }}, 1.93);
        tl.set("#{P}5-layer-b", {{ opacity: 1 }}, 2.05);
        tl.set("#{P}5-layer-a", {{ opacity: 0 }}, 2.08);
        tl.to("#{P}5-dev", {{ ...pE, duration: 0.45, ease: "power2.inOut" }}, 2.55);
        tl.to("#{P}5-save-ring", {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.28, ease: "power3.out" }}, 3.0);
        // Confirm (18.5 s): zoom through the white button into the payoff
        tap("#{P}5-t3", 3.5);
        tl.set("#{P}5-flood", {{ opacity: 1 }}, 3.55);
        tl.to("#{P}5-flood", {{ scale: (far * 2) / bh + 1, duration: 0.32, ease: "power3.in" }}, 3.56);
        tl.set("#{P}5-pay", {{ opacity: 1 }}, 3.88);
        tl.set("#{P}5-dev, #{P}5-flood, #{P}5-k, #{P}5-hB", {{ opacity: 0 }}, 3.9);
        tl.to("#{P}5-pay", {{ backgroundColor: "#d4ff00", duration: 0.3, ease: "power2.inOut" }}, 3.9);
        tl.to("#{P}5-pay-num", {{ scale: 1, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, 3.9);
        tl.to("#{P}5-pay-k", {{ opacity: 1, duration: 0.16, ease: "power2.out" }}, 3.92);
        tl.to(".{P}5-pw", {{ opacity: 1, filter: "blur(0px)", duration: 0.14, ease: "power4.out", stagger: 0.07 }}, 4.2);
        // Black shutter into the Seeker shot
        tl.to("#{P}5-shutter", {{ y: 0, duration: 0.24, ease: "power3.in" }}, 5.26);"""
    return css, body, script


def s_seeker(F, P, lay):
    hx, hy, hs, hl = lay["h"]
    cx, cy, cs, cmode = lay["chips"]
    k, dx, dy = lay["dev"]
    gap = "column" if cmode == "stack" else "row"
    css = f"""
        #{P}6-h {{ left: {hx}px; top: {hy}px; font-size: {hs}px; }}
        #{P}6-chips {{ left: {cx}px; top: {cy}px; font-size: {cs}px; display: flex; flex-direction: {gap}; align-items: flex-start; gap: 18px; }}
        #{P}6-chips .{P}-gk {{ width: 1.3em; height: 1.3em; }}
        #{P}6-pass {{ position: absolute; left: 0; top: 0; }}"""
    inner = f"""
              <img id="{P}6-home" class="{P}-shot" src="assets/images/shot-home.png" alt="FairMark home on Solana Seeker" />
              <img id="{P}6-pass" class="{P}-shot" src="assets/images/shot-pass.png" alt="FairMark Seeker Pass with SGT verified seeker" />{tap_markup(P, f"{P}6-t1", 967, 2520)}"""
    body = f"""{device(P, f"{P}6-dev", inner, "built-for-seeker")}
        <div id="{P}6-h" class="{P}-abs {P}-h">{lines(P, hl, f"{P}6-hw")}</div>
        <div id="{P}6-chips" class="{P}-abs">
          <div class="{P}6-c {P}-k {P}-chip"><span class="{P}-dot"></span>SGT · SKR · Seed Vault</div>
          <div class="{P}6-c {P}-k {P}-chip">{GECKO.format(c=f"{P}-gk")}Data by Coingecko API</div>
        </div>"""
    script = f"""{TAP_JS}
        gsap.set("#{P}6-dev", {{ transformOrigin: "0 0", scale: {k}, x: {dx}, y: {dy} + {int(F["H"] * 0.5)} }});
        gsap.set("#{P}6-pass", {{ x: 1200 }});
        gsap.set(".{P}-tap, .{P}-rip", {{ opacity: 0 }});
        gsap.set(".{P}6-hw", {{ opacity: 0, y: 30 }});
        gsap.set(".{P}6-c", {{ opacity: 0, y: 16 }});
        // The whole phone rises into frame
        tl.to("#{P}6-dev", {{ y: {dy}, duration: 0.5, ease: "expo.out" }}, 0);
        tl.to("#{P}6-dev", {{ scale: {k} * 1.03, x: {dx} - {round(k * 1108 * 0.015, 1)}, y: {dy} - {int(F["H"] * 0.012)}, duration: 3.0, ease: "none" }}, 0.5);
        tl.to(".{P}6-hw", {{ opacity: 1, y: 0, duration: 0.18, ease: "power3.out", stagger: 0.1 }}, 0.12);
        tl.to(".{P}6-c", {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out", stagger: 0.15 }}, 0.7);
        // Tap the Seeker tab (21.75 s): the Seeker Pass pushes in
        tap("#{P}6-t1", 1.25);
        tl.to("#{P}6-pass", {{ x: 0, duration: 0.34, ease: "expo.out" }}, 1.3);
        tl.to("#{P}6-home", {{ x: -360, duration: 0.34, ease: "expo.out" }}, 1.3);"""
    return css, body, script


def s_endcard(F, P, lay):
    W = F["W"]
    ly, ms, ws = lay["lock"]
    tag = lay["tag"]
    ty, ts = tag[0], tag[1]
    tl_lines = tag[2] if len(tag) > 2 else ["See the [acid]real [acid]price."]
    py_, ps = lay["pill"]
    ry, rs = lay["row"]
    cw = 2 * lay.get("cx", W / 2)  # centre line of the end card; the boxes span 0..cw
    rdir = "flex-direction: column; align-items: center; gap: 16px;" if lay.get("row_stack") else "gap: 20px;"
    css = f"""
        #{P}7-lock {{ left: 0; top: {ly}px; width: {cw:g}px; display: flex; justify-content: center; align-items: center; gap: {int(ms * 0.2)}px; }}
        #{P}7-mark {{ width: {ms}px; height: {ms}px; flex: none; overflow: visible; }}
        #{P}7-word {{ font-family: "SpaceGrotesk", sans-serif; font-weight: 700; font-size: {ws}px; letter-spacing: 0.12em; line-height: 1; }}
        #{P}7-tag {{ left: 0; top: {ty}px; width: {cw:g}px; text-align: center; font-size: {ts}px; }}
        #{P}7-pillrow {{ left: 0; top: {py_}px; width: {cw:g}px; display: flex; justify-content: center; }}
        #{P}7-pill {{ background: #ffffff; color: #000000; border-radius: 999px; padding: 0.42em 1.15em; font-weight: 600; font-size: {ps}px; white-space: nowrap; }}
        #{P}7-row {{ left: 0; top: {ry}px; width: {cw:g}px; display: flex; justify-content: center; {rdir} font-size: {rs}px; }}
        #{P}7-row .{P}-gk {{ width: 1.3em; height: 1.3em; }}"""
    body = f"""
        <div id="{P}7-lock" class="{P}-abs" data-beat="mark-lock">{F_MARK.format(c="", pid=f'id="{P}7-f" ', did=f'id="{P}7-dot" ').replace("<svg class=\"\"", f'<svg id="{P}7-mark"')}
          <div id="{P}7-wclip"><div id="{P}7-word" data-var-text="brandName">FAIRMARK</div></div>
        </div>
        <div id="{P}7-tag" class="{P}-abs {P}-h">{lines(P, tl_lines, f"{P}7-tw")}</div>
        <div id="{P}7-pillrow" class="{P}-abs"><div id="{P}7-pill" data-var-text="ctaUrl">fairmark.chainsona.dev</div></div>
        <div id="{P}7-row" class="{P}-abs">
          <div class="{P}7-c {P}-k {P}-chip">{GECKO.format(c=f"{P}-gk")}Data by Coingecko API</div>
          <div class="{P}7-c {P}-k {P}-chip"><span class="{P}-dot"></span>Solana Seeker</div>
        </div>"""
    script = f"""
        gsap.set("#{P}7-f", {{ y: -70, opacity: 0 }});
        gsap.set("#{P}7-dot", {{ scale: 0, svgOrigin: "178 196" }});
        gsap.set("#{P}7-wclip", {{ clipPath: "inset(0% 100% 0% 0%)" }});
        gsap.set(".{P}7-tw", {{ opacity: 0, y: 30 }});
        gsap.set("#{P}7-pill", {{ opacity: 0, scale: 0.9, transformOrigin: "50% 50%" }});
        gsap.set(".{P}7-c", {{ opacity: 0, y: 12 }});
        // The F lands and the Acid Volt dot snaps on the final hit (24.0 s)
        tl.to("#{P}7-f", {{ y: 0, opacity: 1, duration: 0.22, ease: "expo.out" }}, 0);
        tl.to("#{P}7-dot", {{ scale: 1, duration: 0.22, ease: "back.out(2.4)" }}, 0.06);
        tl.to("#{P}7-wclip", {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.38, ease: "power3.out" }}, 0.18);
        tl.to(".{P}7-tw", {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out", stagger: 0.08 }}, 0.5);
        tl.to("#{P}7-pill", {{ opacity: 1, scale: 1, duration: 0.22, ease: "expo.out" }}, 0.85);
        tl.to(".{P}7-c", {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out", stagger: 0.12 }}, 1.1);"""
    return css, body, script


BUILDERS = {"hook": s_hook, "ledger": s_ledger, "traps": s_traps, "consensus": s_consensus,
            "guardrail": s_guardrail, "seeker": s_seeker, "endcard": s_endcard}


def index_html(fmt, F):
    W, H, P = F["W"], F["H"], F["P"]
    glow = {"landscape": "78% 58%", "vertical": "50% 70%", "square": "74% 60%"}[fmt]
    slots = []
    for num, name, start, dur in SCENES:
        cid = f"{P}{num}-{name}"
        hold = ' data-hold="true"' if num == 7 else ""
        slots.append(f"""
      <div id="{cid}" class="clip scene-slot" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html"
        data-start="{start}" data-duration="{dur}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}"{hold}></div>""")
    taps = []
    for i, t in enumerate(TAPS, 1):
        start = round(t + 1 / 30 - 0.073, 3)  # click.mp3 peaks 0.073 s into the file
        taps.append(f"""
      <audio id="sfx-tap-{i}" class="clip" src="assets/sfx/click.mp3" data-start="{start}" data-duration="0.36" data-track-index="{2 + (i % 2)}" data-volume="0.45"></audio>""")
    return f"""<!doctype html>
<html
  lang="en"
  data-resolution="{F["res"]}"
  data-composition-variables='[
    {{"id":"brandName","type":"string","label":"Brand Name","default":"FAIRMARK"}},
    {{"id":"ctaUrl","type":"string","label":"CTA URL","default":"fairmark.chainsona.dev"}}
  ]'
>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{FONTS}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000000; color: #ffffff; font-family: "PlusJakartaSans", sans-serif; -webkit-font-smoothing: antialiased; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #000000; }}
      /* Carbon Monolith ground: OLED black, faint 64 px grid, Acid Volt light behind the phone */
      #ground {{ position: absolute; inset: 0; background:
        radial-gradient(60% 55% at {glow}, rgba(212, 255, 0, 0.07), rgba(212, 255, 0, 0) 70%),
        linear-gradient(rgba(255, 255, 255, 0.025) 1px, transparent 1px) 0 0 / 64px 64px,
        linear-gradient(90deg, rgba(255, 255, 255, 0.025) 1px, transparent 1px) 0 0 / 64px 64px,
        #000000; }}
      .scene-slot {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="{F["id"]}" data-width="{W}" data-height="{H}" data-duration="{DURATION:g}" data-motion-blur="on">
      <div id="ground" data-layout-ignore></div>
      <!-- Scenes (track 0) -->{"".join(slots)}

      <!-- Music bed (track 1): ElevenLabs Music take 2 (shared/music/plan.json), drives from the first beat, final impact at 24.0 s -->
      <audio id="music" class="clip" src="assets/music/bed.mp3" data-start="0" data-duration="{DURATION:g}" data-track-index="1" data-volume="0.8"></audio>

      <!-- Taps only (tracks 2-3): soft clicks on the four on-screen touches -->{"".join(taps)}
    </div>
    <script>
      const master = gsap.timeline({{ paused: true }});
      // The root only keeps time; each scene drives its own timeline.
      master.to({{}}, {{ duration: {DURATION:g} }}, 0);
      window.__timelines["{F["id"]}"] = master;
    </script>
  </body>
</html>
"""


def sync_assets(dst: Path):
    (dst / "assets" / "images").mkdir(parents=True, exist_ok=True)
    (dst / "assets" / "music").mkdir(parents=True, exist_ok=True)
    (dst / "assets" / "sfx").mkdir(parents=True, exist_ok=True)
    (dst / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    for f in (HERE / "images").glob("*.png"):
        shutil.copy2(f, dst / "assets" / "images" / f.name)
    shutil.copy2(HERE / "music" / "bed.mp3", dst / "assets" / "music" / "bed.mp3")
    shutil.copy2(HERE / "music" / "plan.json", dst / "assets" / "music" / "plan.json")
    src_root = VIDEO / "landscape" / "assets"
    for f in (src_root / "fonts").glob("*.ttf"):
        if not (dst / "assets" / "fonts" / f.name).exists():
            shutil.copy2(f, dst / "assets" / "fonts" / f.name)
    if not (dst / "assets" / "sfx" / "click.mp3").exists():
        shutil.copy2(src_root / "sfx" / "click.mp3", dst / "assets" / "sfx" / "click.mp3")


def main():
    for fmt, F in FORMATS.items():
        dst = VIDEO / fmt
        (dst / "compositions").mkdir(parents=True, exist_ok=True)
        sync_assets(dst)
        for old in (dst / "compositions").glob("*.html"):
            old.unlink()
        for num, name, start, dur in SCENES:
            css, body, script = BUILDERS[name](F, F["P"], L[fmt][name])
            (dst / "compositions" / f'{F["P"]}{num}-{name}.html').write_text(
                scene_file(F["P"], num, name, F["W"], F["H"], css, body, script))
        (dst / "index.html").write_text(index_html(fmt, F))
        for cfg in ("hyperframes.json", "package.json", "meta.json"):
            if not (dst / cfg).exists():
                src = json.loads((VIDEO / "vertical" / cfg).read_text())
                if cfg == "package.json":
                    src["name"] = fmt
                if cfg == "meta.json":
                    src["id"] = src["name"] = fmt
                (dst / cfg).write_text(json.dumps(src, indent=2) + "\n")
        print("wrote", dst.relative_to(VIDEO))


if __name__ == "__main__":
    main()
