"""Measure RGB8 atlas cells and verify non-window emissive for both revisions."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def load(path):
    return np.asarray(Image.open(path).convert("RGB"))


def report(folder, baseline):
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    name = manifest["asset"]
    atlas = load(folder / f"{name}_BaseColor.png")
    cells = manifest["atlas"]["cells"]
    keys = ("wall_main", "brick_base", "plaster_white") if "wall_main" in cells else (
        "stone", "ceramic", "plaster", "granite", "granite_base", "roof_deck", "tank",
        "antenna_panel", "letter_grill", "letter_pc",
    )
    print(name, manifest["tris"], f"windows={manifest['windows']}")
    for key in keys:
        if key not in cells:
            continue
        c = cells[key]
        x, y, w, h = c["rect"]
        data = atlas[y:y + h, x:x + w]
        groups = {"cell": data.reshape(-1, 3)}
        if key in ("wall_main", "brick_base", "stone", "ceramic"):
            tw, th = c["tile"]
            u = (((np.arange(w) + .5) * c["variants"] / w) % 1)[None, :] * tw
            v = (1 - (np.arange(h) + .5) / h)[:, None] * th
            if key.startswith(("wall", "brick")):
                joint = ((v % .075) < .011) | (((u + .115 * (np.floor(v / .075) % 2)) % .23) < .009)
            else:
                mx, my, edge = (1.15, .775, .009 if baseline else .0045) if key == "stone" else (
                    .16, .30, .008 if baseline else .004)
                dx = np.minimum(u % mx, mx - u % mx)
                dy = np.minimum(v % my, my - v % my)
                joint = np.minimum(dx, dy) < edge
            groups = {"face": data[~joint], "joint": data[joint]}
            if key == "brick_base":
                first = np.broadcast_to(v < .12, joint.shape)
                groups = {"foot-face": data[first & ~joint], "foot-joint": data[first & joint]}
        for label, pixels in groups.items():
            q = np.percentile(pixels @ np.array([.2126, .7152, .0722]), (10, 50, 90))
            print(f" {key:16} {label:10} n={len(pixels):7} "
                  f"RGB={np.median(pixels, axis=0).astype(int).tolist()} "
                  f"Y'={np.round(q, 1).tolist()}")
    for stage in ("", "_LOD1", "_LOD2"):
        glow = load(folder / f"{name}{stage}_Emissive.png")
        hh, ww = glow.shape[:2]
        interior = glow.copy()
        if "wall_main" in cells:
            # Atlas padding repeats the lit window pixels around the source cell.
            pad = manifest["atlas"]["pad"]
            ratio = hh / atlas.shape[0]
            for key, cell in cells.items():
                if key != "window":
                    continue
                x, y, w, h = cell["rect"]
                x0, y0 = np.floor(np.array([x - pad, y - pad]) * ratio).astype(int)
                x1, y1 = np.ceil(np.array([x + w + pad, y + h + pad]) * ratio).astype(int)
                interior[max(y0, 0):min(y1, hh), max(x0, 0):min(x1, ww)] = 0
        outside_max = int(interior.max())
        print(f" {stage or 'MAIN'} {ww}x{hh} emissive max={glow.max()} exterior max={outside_max}")
        assert outside_max == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    report(args.before, baseline=True)
    report(args.after, baseline=False)
