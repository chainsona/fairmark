"""Build a full Solana Seeker frame (PNG with a transparent display) from the Seeker press render.

The press render shows the phone from its top edge down to about 85 % of its height. The missing
bottom is rebuilt from the top edge, mirrored, so the outline closes; the display is cut out so
real app screenshots sit under the frame. Output is 2x the render's pixels.

usage: python3 build_seeker_frame.py SOURCE.png OUT.png
"""
import subprocess, sys
import numpy as np

SRC, OUT = sys.argv[1], sys.argv[2]
W0, H0 = 1080, 1080
img = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                   capture_output=True, check=True).stdout, np.uint8).reshape(H0, W0, 3).astype(np.float32)

# Geometry measured on the render (source px)
X0, X1 = 262, 816            # canvas columns (outline 268..811 plus side keys)
TOP, BOT = 77.5, 1211.5      # outer outline top / rebuilt bottom
OL, OR, R = 268.0, 812.0, 82.0
DL, DR, DT = 298.0, 780.0, 108.0     # display left/right/top
DB = DT + (DR - DL) * 2670 / 1200     # display bottom from the screenshot aspect
DR_RAD = 52.0
Y0, Y1 = 76, 1214
FADE0, FADE1 = 960, 1030

cw, ch = X1 - X0, Y1 - Y0
canvas = np.zeros((ch, cw, 3), np.float32)
for yy in range(ch):
    y = Y0 + yy
    top_row = img[min(y, 1039), X0:X1]
    src = int(round(TOP + (BOT - y)))            # mirrored row from the top edge
    mir_row = img[min(max(src, 0), 1039), X0:X1]
    if y <= FADE0:
        row = top_row
    elif y >= FADE1:
        row = mir_row
    else:
        t = (y - FADE0) / (FADE1 - FADE0)
        t = t * t * (3 - 2 * t)
        row = top_row * (1 - t) + mir_row * t
    canvas[yy] = row

# Upscale 2x (Lanczos + light unsharp), back to numpy
S = 2
up = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{cw}x{ch}", "-i", "-",
                     "-vf", f"scale={cw*S}:{ch*S}:flags=lanczos,unsharp=5:5:0.6:5:5:0",
                     "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                    input=np.clip(canvas, 0, 255).astype(np.uint8).tobytes(), capture_output=True, check=True).stdout
up = np.frombuffer(up, np.uint8).reshape(ch * S, cw * S, 3)

# Analytic anti-aliased masks at 2x
yy, xx = np.mgrid[0:ch * S, 0:cw * S].astype(np.float32)
sx = X0 + (xx + 0.5) / S
sy = Y0 + (yy + 0.5) / S

def rrect_alpha(l, t, r, b, rad):
    cx = np.clip(sx, l + rad, r - rad)
    cy = np.clip(sy, t + rad, b - rad)
    d = np.sqrt((sx - cx) ** 2 + (sy - cy) ** 2) - rad
    inside = (sx >= l + rad) & (sx <= r - rad) | (sy >= t + rad) & (sy <= b - rad)
    edge = np.minimum(np.minimum(sx - l, r - sx), np.minimum(sy - t, b - sy))
    dist = np.where(inside, -edge, d)
    return np.clip(0.5 - dist * S, 0, 1)

outer = rrect_alpha(OL + 0.5, TOP + 0.5, OR - 0.5, BOT - 0.5, R)
# side keys measured on the render: left x 264-268 at rows 466-534 and 581-664 (mirrored keys are not drawn)
keys = np.zeros_like(outer)
for (a, b) in [(466, 534), (581, 664)]:
    keys = np.maximum(keys, ((sx >= 264.5) & (sx <= 269) & (sy >= a) & (sy <= b)).astype(np.float32))
outer = np.maximum(outer, keys)
display = rrect_alpha(DL, DT, DR, DB, DR_RAD)
alpha = np.clip(outer - display, 0, 1)

rgba = np.dstack([up, (alpha * 255).astype(np.uint8)])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{cw*S}x{ch*S}", "-i", "-", OUT],
               input=rgba.tobytes(), check=True)
print({"frame_px": [cw * S, ch * S],
       "display_px": {"left": round((DL - X0) * S, 1), "top": round((DT - Y0) * S, 1),
                      "width": round((DR - DL) * S, 1), "height": round((DB - DT) * S, 1), "radius": DR_RAD * S},
       "camera_px": {"cx": round((540 - X0) * S, 1), "cy": round((132 - Y0) * S, 1)}})
