# -*- coding: utf-8 -*-
"""신탄진 단독주택 04 (2x2, T4: 1층 근린상가 2곳 + 2층 적갈 벽돌 주거 + 평지붕 파라펫·옥상 물탱크)."""
from pathlib import Path
from dataclasses import replace
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import detached_core as DC
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "saeyeoul-shop-04"))
from surface_weather_04 import surface_weather


def sill_weather(spec, main):
    planes = []
    for axis, plane, normal in ((1, 0., -1), (1, spec.depth, 1),
                                (0, -spec.width / 2, -1), (0, spec.width / 2, 1)):
        sills = {}
        for face, tag in zip(main.faces, main.tags):
            if tag != "granite":
                continue
            pts = [main.verts[i] for i in face]
            a, b, z = zip(*pts)
            depth = (a, b)[axis]
            span = (b, a)[axis]
            if min(z) != max(z) or not (
                abs(min(depth) - min(plane + normal * .002, plane + normal * .062)) < 1e-6
                and abs(max(depth) - max(plane + normal * .002, plane + normal * .062)) < 1e-6
            ):
                continue
            sills.setdefault(round(z[0], 3), set()).add((round(min(span), 4), round(max(span), 4)))
        zones = []
        for z, pieces in sorted(sills.items()):
            bounds = []
            for lo, hi in sorted(pieces):
                if bounds and lo <= bounds[-1][1] + .001:
                    bounds[-1] = (bounds[-1][0], max(hi, bounds[-1][1]))
                else:
                    bounds.append((lo, hi))
            for lo, hi in bounds:
                for tip, delta, length in ((lo, -9, .46), (hi, -11, .56)):
                    zones.append((tip - .06, tip + .06, z - .064 - length, z - .064, "runoff", delta))
        assert zones
        planes.append((axis, plane, "wall_main", zones))
        planes.append((axis, plane, "brick_base", zones))
    return planes


def build():
    spec = replace(DC.PRESETS["04"], shop_name="돌모루 철물·건재", shop_tel="",
                   shop_name2="달보리", shop_tel2="", vert_sign="돌모루 철물")
    atlas = DC.build_atlas(spec)
    mortar = (132, 125, 117)
    brick = (130, 84, 71)
    atlas.cells["wall_main"].update(color=brick, painter=DC._make_brick_painter(spec.seed, mortar))
    atlas.cells["brick_soldier"].update(color=brick, painter=DC._make_soldier_painter(spec.seed, mortar))

    paint_brick = DC._make_brick_painter(spec.seed, mortar)

    def paint_base(ctx):
        paint_brick(ctx)
        x, z = ctx.meters()
        top = .265 + .035 * DC.np.sin(x * 2 * DC.np.pi / 2.3)
        damp = DC.np.clip((top - z) / .16, 0, 1)
        ctx.rgb[...] -= 9 * damp[..., None]

    atlas.add("brick_base", color=brick, px=256, variants=3, tile=(2.3, 2.4),
              ctrl=(0, 255, 0), gloss=.24, normal_strength=3.2, painter=paint_base)
    bake_weather = surface_weather(DC.K, atlas, 512, 100, (0, 255, 0))
    main, wins = DC.build_stage(spec, atlas, 0)
    lod1, _ = DC.build_stage(spec, atlas, 1)
    lod2, _ = DC.build_stage(spec, atlas, 2)
    # The existing street-level wall quads start a world UV tile at ground level.
    # Remap those exterior faces to an equivalent brick tile with dampening only at its foot.
    atlas.layout()
    old = atlas.cells["wall_main"]["rect"]
    new = atlas.cells["brick_base"]["rect"]
    for i, (tag, face) in enumerate(zip(main.tags, main.faces)):
        if tag != "wall_main":
            continue
        x, y, z = zip(*(main.verts[j] for j in face))
        exterior = ((max(x) == min(x) and abs(x[0]) == spec.width / 2) or
                    (max(y) == min(y) and y[0] in (0., spec.depth)))
        if not exterior or min(z) != 0 or max(z) < .001:
            continue
        shift = atlas.size
        main.uvs[i] = [
            ((new[0] + (u * shift - old[0]) * new[2] / old[2]) / shift,
             1 - (new[1] + ((1 - v) * shift - old[1]) * new[3] / old[3]) / shift)
            for u, v in main.uvs[i]
        ]
        main.tags[i] = "brick_base"
    assert "brick_base" in main.tags
    assert spec.front_rot == 0
    bake_weather(main, sill_weather(spec, main))
    DC.K.export_asset(spec.name, 1, dict(main=main, lod1=lod1, lod2=lod2, windows=wins),
                      atlas, DC.K.out_dir_from_argv("output"), lod2_tex=512, lot=spec.lot,
                      front_yard=spec.front_yard,
                      notes=dict(archetype=spec.archetype, palette=spec.wall_palette,
                                 roof=spec.roof_type, seed=spec.seed))

if __name__ == "__main__":
    build()
