"""두 새여울 재빌드의 알베도와 외부 발광을 확인한다."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


def crop(array, cell):
    x, y, w, h = cell["rect"]
    return array[y:y + h, x:x + w]


def tile_distance(cell):
    _, _, w, h = cell["rect"]
    u = (np.arange(w) + .5) / w * cell["tile"][0] / .16
    v = (1 - (np.arange(h) + .5) / h) * cell["tile"][1] / .30
    return np.minimum(abs(u - u.round())[None, :] * .16, abs(v - v.round())[:, None] * .30)


def describe(pixels):
    luminance = pixels @ np.array([.2126, .7152, .0722])
    vmax = pixels.max(axis=1)
    saturation = (vmax - pixels.min(axis=1)) / np.maximum(vmax, 1)
    return {
        "n": len(pixels),
        "rgb_p50": np.median(pixels, axis=0).round(1).tolist(),
        "luma_p10_p50_p90": np.percentile(luminance, [10, 50, 90]).round(1).tolist(),
        "s_p50": round(float(np.median(saturation)), 3),
    }


def verify_downspout(asset, rgb, cell):
    from shop_revision import K, downspout

    atlas = K.Atlas(size=256)
    for region in ("drain_pipe", "iron_dark"):
        atlas.add(region, px=32)
    mesh = K.MeshBuilder(atlas)
    top = 7.53 if asset.startswith("SaeyeoulShop02") else 9.73
    downspout(mesh, 0., 0., top)
    points = np.array(mesh.verts)
    shaft = points[np.isclose(points[:, 2], top)]
    diameter, center, gap = np.ptp(shaft[:, 0]), (shaft[:, 1].min() + shaft[:, 1].max()) / 2, shaft[:, 1].min()
    bracket_mounts = points[np.isclose(points[:, 1], -.002)]
    levels = np.unique(np.round(bracket_mounts[:, 2] + .014, 6))[::2]
    outlet = next(face for face in mesh.faces if len(face) == 3
                  and np.allclose(points[list(face), 2], .09))
    a, b, c = points[list(outlet)]
    outlet_down = np.cross(b - a, c - a)[2] < 0.
    color = describe(crop(rgb, cell).reshape(-1, 3))["rgb_p50"]
    assert .09 <= diameter <= .11 and .04 <= gap <= .06
    assert len(levels) >= 2 and np.allclose(np.diff(levels), 1.80)
    assert outlet_down and color == [121., 123., 119.]
    print(f"downspout diameter={diameter:.3f} m wall_center={center:.3f} m surface_gap={gap:.3f} m "
          f"brackets={levels.tolist()} m outlet_down={outlet_down} rgb_p50={color}")


def inspect(folder, phase, swatch, row):
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    asset = manifest["asset"]
    cells = manifest["atlas"]["cells"]
    color_path = folder / f"{asset}_BaseColor.png"
    rgb = np.array(Image.open(color_path).convert("RGB"))
    print(phase, asset, "BaseColor SHA256", sha256(color_path.read_bytes()).hexdigest())
    draw = ImageDraw.Draw(swatch)
    for col, key in enumerate(("ceramic", "plaster", "wood", "roof_deck")):
        sample = crop(rgb, cells[key])
        if key == "ceramic":
            # Fixed mask in both outputs: excludes the same physical 8 mm near every joint.
            d = tile_distance(cells[key])
            subsets = {"face": sample[d >= .008], "joint_core": sample[d <= .00225]}
        else:
            subsets = {"cell": sample.reshape(-1, 3)}
        for name, pixels in subsets.items():
            print(key, name, json.dumps(describe(pixels)))
        swatch.paste(Image.fromarray(sample).resize((190, 190), Image.Resampling.LANCZOS), (col * 200, row + 33))
        draw.text((col * 200 + 4, row + 12), f"{phase} {key}", fill="black")
    print("tris", manifest["tris"])
    if phase == "after":
        verify_downspout(asset, rgb, cells["drain_pipe"])

    # LOD2 uses the same atlas layout scaled 1:4. Include the 16 px extruded
    # border of the one allowed emissive cell in the window mask.
    x, y, w, h = cells["window"]["rect"]
    pad = manifest["atlas"]["pad"]
    for suffix in ("", "_LOD1", "_LOD2"):
        with Image.open(folder / f"{asset}{suffix}_Emissive.png") as image:
            emission = np.array(image.convert("RGB"))
        scale = manifest["atlas"]["size"] // emission.shape[0]
        max_emis = int(emission.max())
        emission[(y - pad) // scale:(y + h + pad + scale - 1) // scale,
                 (x - pad) // scale:(x + w + pad + scale - 1) // scale] = 0
        exterior = int(emission.max())
        print(suffix or "MAIN", "emissive max", max_emis, "outside window+padding max", exterior)
        assert exterior == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--swatch", type=Path, required=True)
    args = parser.parse_args()
    canvas = Image.new("RGB", (800, 460), "white")
    inspect(args.before, "before", canvas, 0)
    inspect(args.after, "after", canvas, 230)
    canvas.save(args.swatch)
