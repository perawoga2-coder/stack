#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
# Copyright (C) 2026 Maker Hip
"""FM Monitor's test (app/tests/mirror.txt): each mirror_N.syx the simulator wrote is decoded as the app's viewer does
(fm1-base tools/fm1_mirror.py Screen) and compared, pixel by pixel, with mirror_N.bin (the screen's pixels, RGB565,
high byte first). A line FAIL for each pair that differs; exit 1 then.

    python3 tools/mirror_check.py DIR [--base PATH-TO-fm1-base]
"""
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
base = os.path.join(HERE, "..", "base")
if "--base" in sys.argv:
    base = sys.argv[sys.argv.index("--base") + 1]
sys.path.insert(0, os.path.join(base, "tools"))
import fm1_mirror as M  # noqa: E402


def main(d):
    fails, n = 0, 0
    for syx in sorted(glob.glob(os.path.join(d, "mirror_*.syx"))):
        bn = syx[:-4] + ".bin"
        name = os.path.basename(syx)[:-4]
        n += 1
        scr = M.Screen()
        with open(syx, "rb") as f:
            for pkt in M.split(f.read()):
                scr.frame(pkt)
        if not os.path.exists(bn):
            print(f"FAIL {name}: no screen file")
            fails += 1
            continue
        with open(bn, "rb") as f:
            raw = f.read()
        want = [raw[2 * i] << 8 | raw[2 * i + 1] for i in range(M.W * M.H)]
        diff = sum(1 for a, b in zip(scr.px, want) if a != b)
        if scr.bad or not scr.frames or diff:
            print(f"FAIL {name}: {scr.bad} damaged frames of {scr.frames}, {diff} pixels differ")
            fails += 1
        else:
            print(f"  ok {name}: {scr.frames} frames, the screen is the same, pixel by pixel")
    if not n:
        print("FAIL no mirror_N.syx in", d)
        return 1
    return 1 if fails else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(args[0] if args else "."))
