"""Generate the FairMark judge's cut (1920 x 1080, ~2:30) from the recorded Seeker footage.

    python3 launch-kit/video/judges-cut/beats.py       # storyboard.json (narration per beat)
    motiongen voice storyboard.json -o assets/voiceover.wav --retime
    python3 launch-kit/video/judges-cut/build.py       # phone tracks, compositions, index.html

Timing comes from storyboard.retimed.json (the measured voice takes); word onsets from
assets/voiceover.words.json land taps and numbers on the spoken word. The phone tracks
(assets/phone-app.mp4, assets/phone-seeker.mp4) are cut from assets/clips/*.mp4 with ffmpeg so
each beat plays its footage from the beat start and holds the last frame to the beat end.
Edit this file and run it again; hand edits to the generated files are overwritten.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIDEO = HERE.parent
sys.path.insert(0, str(HERE))
from beats import BEATS  # noqa: E402

FPS = 30
W, H = 1920, 1080
SS = 964 / 1200  # screen px (1200 x 2670) -> device px
FX = 1390  # phone centre line in landscape
COMP_ID = "fairmark-judges-cut"

# ---------------------------------------------------------------- timing
_sb = HERE / "storyboard.retimed.json"
if not _sb.exists():
    _sb = HERE / "storyboard.json"
TIMES = {b["id"]: (b["start"], b["end"]) for b in json.loads(_sb.read_text())["beats"]}
DURATION = 150.0
_last = BEATS[-1]["id"]
TIMES[_last] = (TIMES[_last][0], DURATION)
WORDS = json.loads((HERE / "assets" / "voiceover.words.json").read_text())["words"]


def word(beat, prefix, n=1):
    """Global onset of the n-th word in `beat` that starts with `prefix` (case-insensitive)."""
    hits = [w["start"] for w in WORDS if w["beat"] == beat and w["word"].lower().startswith(prefix.lower())]
    if len(hits) < n:
        raise SystemExit(f"word {prefix!r} #{n} not found in beat {beat}")
    return hits[n - 1]


def beat(bid):
    return next(b for b in BEATS if b["id"] == bid)


def chapter(name):
    bs = [b for b in BEATS if b["chapter"] == name]
    return bs, TIMES[bs[0]["id"]][0], TIMES[bs[-1]["id"]][1]


# Touches on the device, in clip seconds (assets/clips, 30 fps): about 0.13 s before the first
# frame the touch changes (measured by frame difference around each touch point). ("tap", x, y) or ("swipe", x, y1, y2, seconds); screen px.
TOUCHES = {
    "flow": [(4.76, "tap", 600, 1840), (9.27, "tap", 1033, 1478), (12.69, "swipe", 600, 2000, 1000, 0.6),
             (16.52, "tap", 450, 1395), (18.98, "tap", 970, 2440), (24.0, "tap", 600, 1279)],
    "traps": [(2.76, "swipe", 600, 2000, 800, 0.6), (6.02, "swipe", 600, 2000, 1200, 0.6)],
    "markets": [(3.28, "tap", 600, 2490), (6.22, "tap", 214, 330), (8.89, "swipe", 600, 2000, 900, 0.7)],
    "seeker": [(2.5, "tap", 965, 2490), (5.96, "tap", 1015, 400), (9.57, "swipe", 600, 2000, 1100, 0.7)],
    "share": [(4.98, "tap", 238, 1893), (6.45, "tap", 808, 2494), (11.01, "swipe", 600, 2000, 1000, 0.7)],
}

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

BASE_CSS = FONTS + f"""
        #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "PlusJakartaSans", sans-serif; color: #ffffff; }}
        .j-abs {{ position: absolute; }}
        .j-h {{ font-family: "SpaceGrotesk", sans-serif; font-weight: 700; letter-spacing: -0.035em; line-height: 0.98; white-space: nowrap; }}
        .j-m {{ font-family: "JetBrainsMono", monospace; font-weight: 500; white-space: nowrap; }}
        .j-acid {{ color: #d4ff00; }}
        .j-red {{ color: #ff453a; }}
        .j-gray {{ color: #a9adb5; }}
        .j-sub {{ font-size: 38px; font-weight: 500; color: #c9ccd2; white-space: nowrap; }}
        .j-mono {{ font-family: "JetBrainsMono", monospace; font-weight: 500; font-size: 30px; color: #a9adb5; white-space: nowrap; }}
        .j-big {{ font-family: "SpaceGrotesk", sans-serif; font-weight: 700; font-size: 168px; letter-spacing: -0.05em; line-height: 1; white-space: nowrap; }}
        .j-note {{ display: flex; align-items: center; gap: 0.5em; font-weight: 500; color: #a9adb5; white-space: nowrap; }}
        .j-note .j-gk {{ width: 1.25em; height: 1.25em; flex: none; }}

        /* Solana Seeker: real frame from the press render, recorded screen under the glass */
        .j-dev {{ position: absolute; left: 0; top: 0; width: 1108px; height: 2276px; }}
        .j-glow {{ position: absolute; left: -420px; top: 200px; width: 1948px; height: 1900px; background: radial-gradient(closest-side, rgba(212, 255, 0, 0.13), rgba(212, 255, 0, 0)); }}
        .j-screen {{ position: absolute; left: 72px; top: 64px; width: 964px; height: 2145px; border-radius: 104px; overflow: hidden; background: #000000; }}
        .j-scr {{ position: absolute; left: 0; top: 0; width: 1200px; height: 2670px; transform: scale({SS:.6f}); transform-origin: 0 0; }}
        .j-shot {{ position: absolute; left: 0; top: 0; width: 1200px; height: 2670px; display: block; }}
        .j-frame {{ position: absolute; left: 0; top: 0; width: 1108px; height: 2276px; }}
        .j-cam {{ position: absolute; left: 543px; top: 99px; width: 26px; height: 26px; border-radius: 50%; background: #000000; box-shadow: inset 0 0 0 4px #12181b; }}
        .j-tap {{ position: absolute; width: 150px; height: 150px; margin: -75px 0 0 -75px; border-radius: 50%; background: rgba(255, 255, 255, 0.3); border: 4px solid rgba(255, 255, 255, 0.9); }}
        .j-rip {{ position: absolute; width: 150px; height: 150px; margin: -75px 0 0 -75px; border-radius: 50%; border: 4px solid rgba(255, 255, 255, 0.7); }}
        .j-ring {{ position: absolute; border-radius: 44px; border: 8px solid #ff453a; }}"""

JS_HELPERS = """
        const SS = 964 / 1200;
        // Device pose: put screen point (sx, sy) at frame point (fx, fy) at device scale k
        const pose = (k, sy, fy, sx = 600, fx = %d) => ({ scale: k, x: fx - k * (72 + sx * SS), y: fy - k * (64 + sy * SS) });
        const tap = (id, t) => {
          tl.fromTo(id, { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, duration: 0.14, ease: "power2.out", immediateRender: false }, t - 0.14);
          tl.to(id, { scale: 0.82, duration: 0.07, ease: "power2.in" }, t);
          tl.fromTo(id + "-r", { opacity: 0.9, scale: 1 }, { opacity: 0, scale: 2.3, duration: 0.45, ease: "power2.out", immediateRender: false }, t);
          tl.to(id, { opacity: 0, duration: 0.22, ease: "power1.out" }, t + 0.1);
        };
        const swipe = (id, t, dy, d) => {
          tl.fromTo(id, { opacity: 0, scale: 1.4, y: 0 }, { opacity: 1, scale: 1, duration: 0.12, ease: "power2.out", immediateRender: false }, t - 0.12);
          tl.to(id, { y: dy, duration: d, ease: "power1.inOut" }, t);
          tl.to(id, { opacity: 0, duration: 0.2, ease: "power1.out" }, t + d);
        };
        // Callout block: rises in at t, leaves at t2
        const show = (sel, t, t2) => {
          gsap.set(sel, { opacity: 0 });
          tl.fromTo(sel, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.32, ease: "power3.out", immediateRender: false }, t);
          if (t2 !== undefined) tl.to(sel, { opacity: 0, y: -14, duration: 0.24, ease: "power2.in" }, t2 - 0.24);
        };""" % FX


def r(t):
    return round(t, 3)


def lines(rows, cls=""):
    """Headline rows; words prefixed [acid] or [red] are coloured."""
    out = []
    for row in rows:
        parts = []
        for w in row.split(" "):
            c = ""
            for tag in ("acid", "red"):
                if w.startswith(f"[{tag}]"):
                    w, c = w[len(tag) + 2:], f"j-{tag}"
            parts.append(f'<span class="{c}">{w}</span>' if c else w)
        out.append(f'<div class="{cls}">{" ".join(parts)}</div>')
    return "".join(out)


def device(did, inner, extra=""):
    return f"""
        <div id="{did}" class="j-dev" data-layout-allow-overflow data-layout-allow-overlap{extra}>
          <div class="j-glow" data-layout-ignore></div>
          <div class="j-screen">
            <div class="j-scr">{inner}
            </div>
          </div>
          <img class="j-frame" src="assets/images/seeker-frame.png" alt="" />
          <div class="j-cam"></div>
        </div>"""


def scene_file(cid, css, body, script):
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>{BASE_CSS}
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


# ---------------------------------------------------------------- media
def run(cmd):
    subprocess.run(cmd, check=True)


def clip_frames(name):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                          "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0",
                          str(HERE / "assets" / "clips" / f"{name}.mp4")], capture_output=True, text=True)
    return int(out.stdout.strip())


def build_track(name, chap):
    """Cut one phone track for a chapter; return touches in chapter-local seconds."""
    bs, c0, c1 = chapter(chap)
    segs, touches = [], []
    for b in bs:
        clip, cin, cout = b["phone"]
        b0, b1 = TIMES[b["id"]]
        nseg = round(b1 * FPS) - round(b0 * FPS)
        f_in = round(cin * FPS)
        nplay = min(round((cout - cin) * FPS), nseg, clip_frames(clip) - f_in)
        segs.append((clip, f_in, nplay, nseg - nplay))
        for t, kind, *rest in TOUCHES[clip]:
            if cin <= t < cin + nplay / FPS:
                touches.append((r(b0 - c0 + t - cin), kind, *rest))
    spec = json.dumps(segs)
    out = HERE / "assets" / f"phone-{name}.mp4"
    stamp = out.with_suffix(".json")
    if not (out.exists() and stamp.exists() and json.loads(stamp.read_text()).get("spec") == spec):
        cmd, fc = ["ffmpeg", "-v", "error", "-y"], []
        for i, (clip, f_in, nplay, nhold) in enumerate(segs):
            cmd += ["-i", str(HERE / "assets" / "clips" / f"{clip}.mp4")]
            fc.append(f"[{i}:v]trim=start_frame={f_in}:end_frame={f_in + nplay},setpts=PTS-STARTPTS,"
                      f"tpad=stop_mode=clone:stop={nhold}[v{i}]")
        fc.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0,fps={FPS},format=yuv420p[out]")
        cmd += ["-filter_complex", ";".join(fc), "-map", "[out]", "-c:v", "libx264", "-crf", "18",
                "-preset", "medium", "-g", "15", "-movflags", "+faststart", str(out)]
        run(cmd)
        stamp.write_text(json.dumps({"spec": spec, "frames": sum(s[2] + s[3] for s in segs)}) + "\n")
        print("cut", out.relative_to(HERE))
    return touches, c0, c1


def still(name, raw, t):
    dst = HERE / "assets" / "images" / f"{name}.png"
    if not dst.exists():
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(HERE / "footage" / raw), "-frames:v", "1", str(dst)])


def sync_assets():
    a = HERE / "assets"
    for d in ("images", "fonts", "sfx"):
        (a / d).mkdir(parents=True, exist_ok=True)
    shutil.copy2(VIDEO / "shared" / "images" / "seeker-frame.png", a / "images" / "seeker-frame.png")
    for f in (VIDEO / "landscape" / "assets" / "fonts").glob("*.ttf"):
        shutil.copy2(f, a / "fonts" / f.name)
    shutil.copy2(VIDEO / "landscape" / "assets" / "sfx" / "click.mp3", a / "sfx" / "click.mp3")
    still("still-ranked", "jc-flow.mp4", 15.5)  # four CRCL mints, CRCLON +2803.3 bps
    still("still-home", "jc-flow.mp4", 2.0)


# ---------------------------------------------------------------- shared markup
def touch_markup(prefix, touches):
    html, js = [], []
    for i, (t, kind, x, y, *rest) in enumerate(touches, 1):
        tid = f"{prefix}-t{i}"
        html.append(f'\n              <div id="{tid}" class="j-tap" style="left: {x}px; top: {y}px"></div>')
        if kind == "tap":
            html.append(f'\n              <div id="{tid}-r" class="j-rip" style="left: {x}px; top: {y}px"></div>')
            js.append(f'        tap("#{tid}", {t});')
        else:
            y2, d = rest
            js.append(f'        swipe("#{tid}", {t}, {y2 - y}, {d});')
    return "".join(html), "\n".join(js)


def callout(cid, head=None, big=None, big_cls="", sub=None, mono=None, rows=None, extra=None):
    """Left-column block. Positions: head 250, big 470, sub 668, mono 728 (rows replace big)."""
    parts = []
    up = 0 if (big or rows) else 218  # no number: the lines sit right under the headline
    if head:
        parts.append(f'<div id="{cid}-h" class="j-abs j-h" style="left: 120px; top: 250px; font-size: 80px">{lines(head)}</div>')
    if big:
        parts.append(f'<div id="{cid}-big" class="j-abs j-big {big_cls}" style="left: 112px; top: 452px">{big}</div>')
    if rows:
        for i, (txt, cls) in enumerate(rows):
            parts.append(f'<div id="{cid}-r{i + 1}" class="j-abs j-m {cls}" style="left: 120px; top: {470 + i * 76}px; font-size: 44px">{txt}</div>')
    if sub:
        parts.append(f'<div id="{cid}-sub" class="j-abs j-sub" style="left: 120px; top: {668 - up}px">{sub}</div>')
    if mono:
        parts.append(f'<div id="{cid}-mono" class="j-abs j-mono" style="left: 120px; top: {728 - up}px">{mono}</div>')
    if extra:
        parts.append(f'<div id="{cid}-x" class="j-abs j-sub" style="left: 120px; top: {800 - up}px">{extra}</div>')
    return "\n        ".join(parts)


# ---------------------------------------------------------------- scenes
def s_hook():
    _, c0, c1 = chapter("hook")
    t_same, t_28 = word("same", "Same"), word("same", "twenty")
    css = """
        #j1-brand { left: 120px; top: 92px; display: flex; align-items: center; gap: 18px; font-size: 34px; }
        #j1-brand .j-mk { width: 1.5em; height: 1.5em; }
        #j1-word { font-family: "SpaceGrotesk", sans-serif; font-weight: 700; letter-spacing: 0.14em; }
        #j1-hA, #j1-hB { left: 120px; top: 196px; font-size: 84px; }
        .j1-row { left: 120px; width: 760px; height: 70px; display: flex; align-items: center; justify-content: space-between; padding: 0 22px; border-radius: 18px; font-size: 36px; font-weight: 500; }
        .j1-row .j-m { font-size: 40px; }
        #j1-row1 { top: 480px; background: #141417; }
        #j1-row2 { top: 562px; background: rgba(255, 69, 58, 0.14); }
        #j1-num { left: 112px; top: 670px; font-size: 168px; color: #ff453a; }
        #j1-sub { left: 120px; top: 862px; }
        #j1-ring { left: 46px; top: 1262px; width: 1108px; height: 426px; }"""
    inner = """
              <img class="j-shot" src="assets/images/still-ranked.png" alt="FairMark ranks four CRCL tokens on Solana Seeker" />
              <div id="j1-ring" class="j-ring"></div>"""
    body = f"""{device("j1-dev", inner)}
        <div id="j1-brand" class="j-abs">{F_MARK.format(c="j-mk", pid="", did="")}<span id="j1-word">FAIRMARK</span></div>
        <div id="j1-hA" class="j-abs j-h">{lines(["Stop overpaying", "for Solana stocks."], "j1-ha")}</div>
        <div id="j1-hB" class="j-abs j-h">{lines(["Same company.", "Same ticker."], "j1-hb")}</div>
        <div id="j1-row1" class="j-abs j1-row"><span>CRCLX · xStocks</span><span class="j-m">$45.25</span></div>
        <div id="j1-row2" class="j-abs j1-row"><span>CRCLON · Ondo</span><span class="j-m j-red">$57.99</span></div>
        <div id="j1-num" class="j-abs j-big">+28%</div>
        <div id="j1-sub" class="j-abs j-sub">same Circle stock, Mon Dec 7, 8:20 p.m. ET</div>"""
    script = f"""
        // Frame 0 is the thumbnail: lockup, hook line, both prices, +28%, the real ranked list. Camera moves from frame 0.
        gsap.set("#j1-dev", {{ transformOrigin: "0 0", ...pose(0.56, 1480, 560) }});
        gsap.set("#j1-hB", {{ opacity: 0 }});
        gsap.set("#j1-num", {{ transformOrigin: "0% 60%" }});
        gsap.set("#j1-ring", {{ transformOrigin: "50% 50%" }});
        tl.to("#j1-dev", {{ ...pose(0.64, 1480, 560), duration: {r(c1 - c0)}, ease: "power1.inOut" }}, 0);
        [0.6, 2.8, 5.0, 7.2].forEach((t) => {{
          tl.to("#j1-ring", {{ scale: 1.03, duration: 0.1, ease: "power2.out" }}, t);
          tl.to("#j1-ring", {{ scale: 1, duration: 0.4, ease: "power2.out" }}, t + 0.1);
        }});
        // "Same company. Same ticker." replaces the hook line on the spoken words
        tl.to(".j1-ha", {{ opacity: 0, y: -20, duration: 0.22, ease: "power2.in", stagger: 0.05 }}, {r(t_same - c0 - 0.3)});
        tl.set("#j1-hB", {{ opacity: 1 }}, {r(t_same - c0 - 0.07)});
        tl.fromTo(".j1-hb", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", stagger: {r(word("same", "Same", 2) - t_same)}, immediateRender: false }}, {r(t_same - c0 - 0.07)});
        // "twenty-eight percent": the Ondo row floods crimson, the number punches
        tl.to("#j1-row2", {{ backgroundColor: "rgba(255, 69, 58, 0.42)", duration: 0.18, ease: "power2.out" }}, {r(t_28 - c0 - 0.07)});
        tl.to("#j1-num", {{ scale: 1.08, duration: 0.09, ease: "power2.out" }}, {r(t_28 - c0 - 0.07)});
        tl.to("#j1-num", {{ scale: 1, duration: 0.4, ease: "expo.out" }}, {r(t_28 - c0 + 0.02)});"""
    return "j1-hook", c0, c1, css, body, script, []


def phone_scene(num, chap, track, poses, callouts, extra_js=""):
    touches, c0, c1 = build_track(track, chap)
    tmark, tjs = touch_markup(f"j{num}", touches)
    inner = f"""
              <video id="j{num}-vid" class="clip j-shot" src="assets/phone-{track}.mp4" data-start="0" data-duration="{r(c1 - c0)}" data-track-index="1" muted playsinline></video>{tmark}"""
    body = device(f"j{num}-dev", inner) + "\n        " + "\n        ".join(c[0] for c in callouts)
    js = [f'        gsap.set("#j{num}-dev", {{ transformOrigin: "0 0", ...pose({poses[0][1]}, {poses[0][2]}, {poses[0][3]}) }});',
          '        gsap.set(".j-tap, .j-rip", { opacity: 0 });']
    for t, k, sy, fy, d in poses[1:]:
        js.append(f'        tl.to("#j{num}-dev", {{ ...pose({k}, {sy}, {fy}), duration: {d}, ease: "power2.inOut" }}, {r(t - c0)});')
    for _, show_js in callouts:
        js.append(show_js(c0))
    js.append(tjs)
    js.append(extra_js)
    taps = [c0 + t for t, kind, *_ in touches if kind == "tap"]
    return f"j{num}-{chap}", c0, c1, "", body, "\n".join(js), taps


def blk(bid, sel_parts, html, hero=None):
    """A callout for beat `bid`: html, and JS that shows each part (hero words land numbers)."""
    b0, b1 = TIMES[bid]

    def js(c0):
        out = []
        for sel, t, *t_out in sel_parts:
            t = b0 + 0.12 if t is None else t - 0.07
            t2 = t_out[0] if t_out else b1
            out.append(f'        show("{sel}", {r(t - c0)}, {r(t2 - c0)});')
        return "\n".join(out)
    return html, js


def s_app():
    T = TIMES
    poses = [
        (None, 0.64, 1480, 560, 0),
        (T["intro"][0], 0.47, 1335, 540, 0.9),
        (T["consensus"][0] + 0.9, 0.56, 900, 520, 1.0),
        (T["collision"][0] + 0.6, 0.56, 1480, 540, 1.0),
        (T["ranked"][0] + 0.9, 0.54, 1500, 560, 1.0),
        (T["guardrail"][0] + 3.3, 0.6, 1200, 540, 1.0),
        (T["switch"][0] + 0.7, 0.58, 1560, 540, 1.0),
        (T["traps"][0] + 0.4, 0.55, 1350, 540, 1.0),
        (T["traps"][0] + 6.4, 0.55, 1250, 540, 1.0),
    ]
    W_ = word
    callouts = [
        blk("intro", [("#j2a-h", None), ("#j2a-sub", None)],
            callout("j2a", head=["See the", "[acid]real [acid]price."], sub="FairMark on Solana Seeker")),
        blk("consensus", [("#j2b-h", None), ("#j2b-big", W_("consensus", "fifty")), ("#j2b-sub", W_("consensus", "fifty")), ("#j2b-mono", W_("consensus", "boils"))],
            callout("j2b", head=["One fair price"], big="59", sub="venues from the CoinGecko API", mono="Consensus mark $45.29")),
        blk("collision", [("#j2c-h", None), ("#j2c-big", W_("collision", "Four")), ("#j2c-sub", W_("collision", "Four")), ("#j2c-mono", W_("collision", "token"))],
            callout("j2c", head=["One ticker,", "four issuers"], big="4", sub="Solana tokens called CRCL", mono="xStocks · Ondo · Backpack · Securitize")),
        blk("ranked", [("#j2d-h", None), ("#j2d-r1", W_("ranked", "Number", 1)), ("#j2d-r2", W_("ranked", "Number", 2))],
            callout("j2d", head=["Ranked against", "the fair price"], rows=[("#1 CRCLX   -8.8 bps", "j-acid"), ("#2 CRCLON  +2803.3 bps", "j-red")])),
        blk("guardrail", [("#j2e-h", None), ("#j2e-big", W_("guardrail", "twenty")), ("#j2e-sub", W_("guardrail", "twenty")), ("#j2e-mono", W_("guardrail", "sixty"))],
            callout("j2e", head=["Overpay", "guardrail"], big="+$28.12", big_cls="j-red", sub="extra cost per $100", mono="Price impact 67.58%")),
        blk("switch", [("#j2f-h", None), ("#j2f-big", W_("switch", "fourteen")), ("#j2f-sub", W_("switch", "fourteen")), ("#j2f-mono", W_("switch", "twenty")), ("#j2f-x", W_("switch", "Confirm"))],
            callout("j2f", head=["One tap", "to [acid]#1"], big="+$14.06", big_cls="j-acid", sub="saved on a $50 swap", mono="1.1050 CRCLX vs 0.8623 CRCLON", extra="Confirm opens Seed Vault to sign")),
        blk("traps", [("#j2g-h", None), ("#j2g-r1", W_("traps", "quarter"), W_("traps", "nine") - 0.1),
                      ("#j2g-r2", W_("traps", "quarter") + 0.25, W_("traps", "nine") - 0.1),
                      ("#j2g-big", W_("traps", "nine")), ("#j2g-sub", W_("traps", "nine"))],
            callout("j2g", head=["Fake volume,", "dropped"], big="9", sub="venues left out of the price",
                    rows=[("Helix (Futures)", ""), ("$5,101 OI vs $0.27M vol", "j-red")])),
    ]
    return phone_scene(2, "app", "app", poses, callouts)


def s_engine():
    _, c0, c1 = chapter("engine")
    T = TIMES
    w = lambda p, n=1, b="sources": r(word(b, p, n) - c0 - 0.07)  # noqa: E731
    endpoints = [
        ("/rwas/markets", "Tokenized stocks", w("markets")),
        ("/derivatives", "Perp venues, open interest", w("derivatives")),
        ("/onchain/…/token_price", "On-chain prices", w("on")),
        ("/onchain/…/pools", "Pool depth", w("pool")),
        ("/onchain/…/info", "GT score, authorities, top 10", w("safety")),
    ]
    steps = [
        ("1", "Weight venues by open interest", r(word("engine", "weights") - c0 - 0.07)),
        ("2", "Trim outliers to one fair price", r(word("engine", "trims") - c0 - 0.07)),
        ("3", "Drop wash-volume traps", r(word("engine", "drops") - c0 - 0.07)),
        ("4", "Rank mints by cost after slippage", r(word("engine", "ranks") - c0 - 0.07)),
    ]
    css = """
        .j3-card { position: absolute; top: 300px; height: 560px; background: #0e0e11; border: 2px solid #26262c; border-radius: 34px; padding: 40px 40px; }
        #j3-B { left: 520px; width: 680px; }
        #j3-C { left: 1330px; width: 470px; padding: 36px 30px; }
        #j3-Bt { font-size: 58px; margin-bottom: 30px; }
        .j3-line { font-size: 32px; font-weight: 500; color: #c9ccd2; margin-bottom: 18px; white-space: nowrap; }
        #j3-steps { position: absolute; left: 40px; top: 140px; }
        .j3-step { display: flex; gap: 22px; align-items: baseline; font-size: 32px; font-weight: 600; margin-bottom: 26px; white-space: nowrap; }
        .j3-step .j-m { color: #d4ff00; font-size: 30px; }
        #j3-Ct { display: flex; align-items: center; gap: 14px; font-family: "SpaceGrotesk", sans-serif; font-weight: 700; font-size: 44px; letter-spacing: -0.03em; margin-bottom: 26px; }
        #j3-Ct .j-gk { width: 1.1em; height: 1.1em; }
        .j3-ep { margin-bottom: 14px; }
        .j3-ep .j-m { font-size: 28px; color: #d4ff00; }
        .j3-ep .j3-lab { font-size: 28px; color: #a9adb5; white-space: nowrap; }
        #j3-Alab { left: 120px; top: 872px; width: 330px; text-align: center; font-size: 36px; font-weight: 600; }
        #j3-Akey { left: 120px; top: 924px; width: 330px; text-align: center; font-size: 30px; }
        .j3-wire { position: absolute; top: 578px; height: 4px; background: #33343a; }
        #j3-w1 { left: 452px; width: 64px; }
        #j3-w2 { left: 1204px; width: 122px; }
        .j3-pk { position: absolute; top: 572px; width: 16px; height: 16px; border-radius: 50%; background: #d4ff00; }
        #j3-h { left: 120px; top: 120px; font-size: 72px; }"""
    ep_html = "".join(
        f'<div id="j3-ep{i}" class="j3-ep"><div class="j-m">{p}</div><div class="j3-lab">{lab}</div></div>'
        for i, (p, lab, _) in enumerate(endpoints, 1))
    st_html = "".join(
        f'<div id="j3-st{n}" class="j3-step"><span class="j-m">{n}</span><span>{txt}</span></div>' for n, txt, _ in steps)
    dev_inner = '\n              <img class="j-shot" src="assets/images/still-home.png" alt="FairMark Home on Solana Seeker" />'
    body = f"""{device("j3-dev", dev_inner)}
        <div id="j3-Alab" class="j-abs">FairMark app</div>
        <div id="j3-Akey" class="j-abs j-m j-acid">0 API keys inside</div>
        <div id="j3-w1" class="j3-wire"></div><div id="j3-w2" class="j3-wire"></div>
        <div id="j3-p1" class="j3-pk"></div><div id="j3-p2" class="j3-pk"></div>
        <div id="j3-B" class="j3-card">
          <div id="j3-Bt" class="j-h">fairmark.trade</div>
          <div id="j3-lines">
            <div class="j3-line">Hono proxy behind Cloudflare TLS</div>
            <div class="j3-line">Cached, stale-while-revalidate</div>
            <div class="j3-line j-acid">CoinGecko key stays here</div>
          </div>
          <div id="j3-steps">{st_html}</div>
        </div>
        <div id="j3-C" class="j3-card">
          <div id="j3-Ct">{GECKO.format(c="j-gk")}CoinGecko API</div>
          {ep_html}
        </div>
        <div id="j3-h" class="j-abs j-h">
          <div id="j3-hA">Every call goes through our server.</div>
        </div>"""
    t_srv, t_key = r(word("proxy", "server") - c0 - 0.07), r(word("proxy", "No") - c0 - 0.07)
    t_cg = r(word("proxy", "CoinGecko") - c0 - 0.07)
    t_eng = r(TIMES["engine"][0] - c0)
    pk = []
    # data packets: app -> server -> CoinGecko and back, one round trip every 1.2 s
    t = t_srv + 0.4
    while t < c1 - c0 - 1.5:
        pk.append(f'        tl.fromTo("#j3-p1", {{ x: 452, opacity: 1 }}, {{ x: 500, opacity: 1, duration: 0.3, ease: "none", immediateRender: false }}, {r(t)});')
        pk.append(f'        tl.fromTo("#j3-p2", {{ x: 1204, opacity: 1 }}, {{ x: 1310, opacity: 1, duration: 0.4, ease: "none", immediateRender: false }}, {r(t + 0.3)});')
        pk.append(f'        tl.fromTo("#j3-p2", {{ x: 1310, opacity: 1 }}, {{ x: 1204, opacity: 1, duration: 0.4, ease: "none", immediateRender: false }}, {r(t + 0.7)});')
        pk.append(f'        tl.fromTo("#j3-p1", {{ x: 500, opacity: 1 }}, {{ x: 452, opacity: 1, duration: 0.3, ease: "none", immediateRender: false }}, {r(t + 1.1)});')
        t += 1.6
    script = f"""
        gsap.set("#j3-dev", {{ transformOrigin: "0 0", ...pose(0.25, 1335, 580, 600, 285) }});
        gsap.set("#j3-p1, #j3-p2", {{ opacity: 0, left: 0 }});
        gsap.set("#j3-B, #j3-C, #j3-Akey, .j3-step, #j3-w1, #j3-w2", {{ opacity: 0 }});
        gsap.set(".j3-ep", {{ opacity: 0.25 }});
        tl.fromTo("#j3-dev, #j3-Alab", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }}, 0);
        tl.fromTo("#j3-h", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, 0.1);
        tl.fromTo("#j3-C", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {t_cg});
        tl.fromTo("#j3-w1, #j3-w2", {{ opacity: 0, scaleX: 0 }}, {{ opacity: 1, scaleX: 1, transformOrigin: "0 50%", duration: 0.3, ease: "power2.out", immediateRender: false }}, {t_srv});
        tl.fromTo("#j3-B", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {t_srv});
        tl.fromTo("#j3-Akey", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, {t_key});
{chr(10).join(f'        tl.fromTo("#j3-ep{i}", {{ opacity: 0.25, x: 16 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, {tt});' for i, (_, _, tt) in enumerate(endpoints, 1))}
        // The engine: server card swaps its lines for the four steps, each on its spoken word
        tl.to("#j3-lines", {{ opacity: 0, y: -12, duration: 0.24, ease: "power2.in" }}, {r(t_eng - 0.1)});
{chr(10).join(f'        tl.fromTo("#j3-st{n}", {{ opacity: 0, x: 20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, {tt});' for n, _, tt in steps)}
{chr(10).join(pk)}"""
    # headline per beat (one element, text swapped by beat)
    heads = [("proxy", "Every call goes through our server."), ("sources", "Five kinds of CoinGecko data."),
             ("engine", "One fair price per stock.")]
    body = body.replace('<div id="j3-hA">Every call goes through our server.</div>',
                        "".join(f'<div id="j3-h{i}" class="j-abs" style="left: 0; top: 0">{txt}</div>' for i, (_, txt) in enumerate(heads)))
    hjs = []
    for i, (bid, _) in enumerate(heads):
        b0, b1 = TIMES[bid]
        hjs.append(f'        show("#j3-h{i}", {r(b0 - c0 + 0.12)}, {r(b1 - c0) if bid != "engine" else r(c1 - c0 + 1)});')
    script = script.replace('        tl.fromTo("#j3-h", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, 0.1);\n',
                            "\n".join(hjs) + "\n")
    return "j3-engine", c0, c1, css, body, script, []


def s_seeker():
    T = TIMES
    poses = [
        (None, 0.5, 1400, 540, 0),
        (T["markets"][0] + 0.3, 0.52, 1100, 540, 1.0),
        (T["pass"][0] + 1.6, 0.54, 1000, 540, 1.0),
    ]
    callouts = [
        blk("share", [("#j4a-h", None), ("#j4a-sub", word("share", "Telegram")), ("#j4a-mono", word("share", "Share"))],
            callout("j4a", head=["Share any", "Solana mint"], sub="from X, Telegram or any app", mono="Xsc9qv…9qEh  →  NVDA, 4 Solana mints")),
        blk("markets", [("#j4b-h", None), ("#j4b-sub", None)],
            callout("j4b", head=["Markets", "by volume"], sub="Stocks, ETFs and commodities")),
        blk("pass", [("#j4c-h", None), ("#j4c-r1", word("pass", "Seed")), ("#j4c-r2", word("pass", "dot")),
                     ("#j4c-r3", word("pass", "Seeker")), ("#j4c-r4", word("pass", "hides"))],
            callout("j4c", head=["Built for", "[acid]Seeker"], rows=[("Seed Vault connect", ""), (".skr name", ""),
                                                                    ("SGT verified", "j-acid"), ("Hide balances, one tap", "")])),
    ]
    out = phone_scene(4, "seeker", "seeker", poses, callouts)
    # rows in this scene are labels, not numbers: Plus Jakarta, 40 px
    body = out[4].replace('class="j-abs j-m " style', 'class="j-abs" style').replace(
        'class="j-abs j-m j-acid" style', 'class="j-abs j-acid" style').replace("font-size: 44px", "font-size: 40px; font-weight: 600")
    return out[0], out[1], out[2], out[3], body, out[5], out[6]


def s_close():
    _, c0, c1 = chapter("close")
    t_tag = r(word("close", "See") - c0 - 0.07)
    css = """
        #j5-lock { left: 0; top: 268px; width: 1920px; display: flex; justify-content: center; align-items: center; gap: 24px; }
        #j5-mark { width: 124px; height: 124px; flex: none; overflow: visible; }
        #j5-word { font-family: "SpaceGrotesk", sans-serif; font-weight: 700; font-size: 100px; letter-spacing: 0.12em; line-height: 1; }
        #j5-tag { left: 0; top: 452px; width: 1920px; text-align: center; font-size: 112px; }
        #j5-pillrow { left: 0; top: 640px; width: 1920px; display: flex; justify-content: center; }
        #j5-pill { background: #ffffff; color: #000000; border-radius: 999px; padding: 0.42em 1.15em; font-weight: 600; font-size: 46px; white-space: nowrap; }
        #j5-repo { left: 0; top: 774px; width: 1920px; text-align: center; font-size: 32px; color: #c9ccd2; }
        #j5-row { left: 0; top: 842px; width: 1920px; display: flex; justify-content: center; font-size: 30px; }"""
    body = f"""
        <div id="j5-lock" class="j-abs">{F_MARK.format(c="", pid='id="j5-f" ', did='id="j5-dot" ').replace('<svg class=""', '<svg id="j5-mark"')}
          <div id="j5-wclip"><div id="j5-word" data-var-text="brandName">FAIRMARK</div></div>
        </div>
        <div id="j5-tag" class="j-abs j-h">{lines(["See the [acid]real [acid]price."], "j5-tw")}</div>
        <div id="j5-pillrow" class="j-abs"><div id="j5-pill" data-var-text="ctaUrl">fairmark.trade</div></div>
        <div id="j5-repo" class="j-abs j-m">github.com/chainsona/fairmark</div>
        <div id="j5-row" class="j-abs"><div id="j5-attr" class="j-note">{GECKO.format(c="j-gk")}Data by Coingecko API</div></div>"""
    script = f"""
        gsap.set("#j5-f", {{ y: -70, opacity: 0 }});
        gsap.set("#j5-dot", {{ scale: 0, svgOrigin: "178 196" }});
        gsap.set("#j5-wclip", {{ clipPath: "inset(0% 100% 0% 0%)" }});
        gsap.set(".j5-tw, #j5-repo, #j5-attr", {{ opacity: 0, y: 24 }});
        gsap.set("#j5-pill", {{ opacity: 0, scale: 0.9, transformOrigin: "50% 50%" }});
        tl.to("#j5-f", {{ y: 0, opacity: 1, duration: 0.22, ease: "expo.out" }}, 0);
        tl.to("#j5-dot", {{ scale: 1, duration: 0.22, ease: "back.out(2.4)" }}, 0.06);
        tl.to("#j5-wclip", {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.38, ease: "power3.out" }}, 0.22);
        tl.to(".j5-tw", {{ opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, {t_tag});
        tl.to("#j5-pill", {{ opacity: 1, scale: 1, duration: 0.24, ease: "expo.out" }}, {r(t_tag + 0.6)});
        tl.to("#j5-repo", {{ opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, {r(t_tag + 0.9)});
        tl.to("#j5-attr", {{ opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, {r(t_tag + 1.1)});"""
    return "j5-close", c0, c1, css, body, script, []


# ---------------------------------------------------------------- root
def index_html(scenes, taps):
    slots = []
    for cid, c0, c1, *_ in scenes:
        hold = ' data-hold="true"' if cid == scenes[-1][0] else ""
        slots.append(f"""
      <div id="{cid}" class="clip scene-slot" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html"
        data-start="{r(c0)}" data-duration="{r(c1 - c0)}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}"{hold}></div>""")
    clicks = []
    for i, t in enumerate(sorted(taps), 1):
        clicks.append(f"""
      <audio id="sfx-tap-{i}" class="clip" src="assets/sfx/click.mp3" data-start="{r(t + 1 / FPS - 0.073)}" data-duration="0.36" data-track-index="{3 + (i % 2)}" data-volume="0.35"></audio>""")
    return f"""<!doctype html>
<html
  lang="en"
  data-resolution="landscape"
  data-composition-variables='[
    {{"id":"brandName","type":"string","label":"Brand Name","default":"FAIRMARK"}},
    {{"id":"ctaUrl","type":"string","label":"CTA URL","default":"fairmark.trade"}}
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
      /* Carbon Monolith ground: OLED black, Acid Volt light behind the phone */
      #ground {{ position: absolute; inset: 0; background:
        radial-gradient(55% 60% at 72% 56%, rgba(212, 255, 0, 0.06), rgba(212, 255, 0, 0) 70%),
        #000000; }}
      .scene-slot {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="{COMP_ID}" data-width="{W}" data-height="{H}" data-duration="{DURATION:g}">
      <div id="ground" data-layout-ignore></div>
      <!-- Scenes (track 0): hook, app walkthrough, engine, Seeker-native, close -->{"".join(slots)}

      <!-- Voice (track 1): ElevenLabs Brian, one take per beat (storyboard.retimed.json) -->
      <audio id="voiceover" class="clip" src="assets/voiceover.wav" data-start="0" data-duration="{DURATION:g}" data-track-index="1" data-volume="1"></audio>
      <!-- Music bed (track 2): ElevenLabs Music, assets/music/plan.json, under the voice -->
      <audio id="music" class="clip" src="assets/music/bed.mp3" data-start="0" data-duration="{DURATION:g}" data-track-index="2" data-volume="0.2"></audio>

      <!-- Taps only (tracks 3-4): soft clicks on the on-screen touches -->{"".join(clicks)}
    </div>
    <script>
      const master = gsap.timeline({{ paused: true }});
      // The root only keeps time; each scene drives its own timeline.
      master.to({{}}, {{ duration: {DURATION:g} }}, 0);
      window.__timelines["{COMP_ID}"] = master;
    </script>
  </body>
</html>
"""


def main():
    sync_assets()
    (HERE / "compositions").mkdir(exist_ok=True)
    for old in (HERE / "compositions").glob("*.html"):
        old.unlink()
    scenes, taps = [], []
    for fn in (s_hook, s_app, s_engine, s_seeker, s_close):
        cid, c0, c1, css, body, script, t = fn()
        (HERE / "compositions" / f"{cid}.html").write_text(scene_file(cid, css, body, script))
        scenes.append((cid, c0, c1))
        taps += t
    (HERE / "index.html").write_text(index_html(scenes, taps))
    for cfg in ("hyperframes.json", "package.json", "meta.json"):
        if not (HERE / cfg).exists():
            src = json.loads((VIDEO / "vertical" / cfg).read_text())
            if cfg == "package.json":
                src["name"] = "judges-cut"
            if cfg == "meta.json":
                src["id"] = src["name"] = "judges-cut"
                src["createdAt"] = "2026-12-08T07:00:00.000Z"
            (HERE / cfg).write_text(json.dumps(src, indent=2) + "\n")
    print(f"wrote {len(scenes)} scenes, {len(taps)} taps, {DURATION:g} s")


if __name__ == "__main__":
    main()
