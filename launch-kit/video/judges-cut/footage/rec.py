#!/usr/bin/env python3
"""Record one read-only take on the Seeker: rec.py NAME 'action;action;...'
actions: w SECONDS | t X Y | s X1 Y1 X2 Y2 MS | x SHELL ARGS | b (back)
Read-only flows only: never script a Confirm, sign or memo tap.
Logs each action time relative to recording start into NAME.log.json."""
import json, subprocess, sys, time
from pathlib import Path

SER = "SM02E4060322950"
DEV = str(Path(__file__).resolve().parent)  # takes land next to this script
name, script = sys.argv[1], sys.argv[2]


def adb(*a):
    subprocess.run(["adb", "-s", SER, *a], check=True)


rec = subprocess.Popen(["adb", "-s", SER, "shell", "screenrecord", "--bit-rate", "12000000",
                        "--time-limit", "170", f"/sdcard/jc-{name}.mp4"])
time.sleep(1.0)  # screenrecord warm-up; first frame lands ~0.3-0.6 s after launch
t0 = time.time() - 0.6
log = []
for step in [s.strip() for s in script.split(";") if s.strip()]:
    p = step.split()
    at = round(time.time() - t0, 2)
    if p[0] == "w":
        time.sleep(float(p[1]))
        continue
    if p[0] == "t":
        adb("shell", "input", "tap", p[1], p[2])
        log.append({"t": at, "tap": [int(p[1]), int(p[2])]})
    elif p[0] == "s":
        adb("shell", "input", "swipe", *p[1:6])
        log.append({"t": at, "swipe": [int(v) for v in p[1:6]]})
    elif p[0] == "x":
        adb("shell", *p[1:])
        log.append({"t": at, "shell": " ".join(p[1:])})
    elif p[0] == "b":
        adb("shell", "input", "keyevent", "KEYCODE_BACK")
        log.append({"t": at, "back": True})
end = round(time.time() - t0, 2)
subprocess.run(["adb", "-s", SER, "shell", "pkill", "-INT", "screenrecord"])
rec.wait(timeout=20)
time.sleep(1.5)
adb("pull", f"/sdcard/jc-{name}.mp4", f"{DEV}/jc-{name}.mp4")
adb("shell", "rm", f"/sdcard/jc-{name}.mp4")
json.dump({"name": name, "end": end, "actions": log}, open(f"{DEV}/jc-{name}.log.json", "w"), indent=1)
print(json.dumps({"name": name, "end": end, "actions": log}))
