"""02·03 수정본 전용 재질과 부속."""
from math import cos, pi, sin
from pathlib import Path

from saeyeoul_shop_common import DC, K, _channels, atlas, board


def revision_atlas(name, signs, out):
    import numpy as np

    seed = int(name[-2:])
    shop02 = seed == 2
    tile = (145, 134, 120) if shop02 else (179, 176, 167)
    mortar = (123, 117, 108) if shop02 else (153, 151, 144)
    cache = out.parent / "work" / f"{name}_sign_graphics.npz"
    a, graphics = atlas(seed, tile, signs, cache,
                        channel_names=("boxing", "food") if shop02 else ("realty",))

    def ceramic(ctx):
        # Painter height is dimensionless. Joint half width here is 4.5 mm.
        joints = ctx.joints(8, 4, width_m=.0045, depth=.16, darken=0, tone=4, seed=seed)
        mix = np.minimum(joints * 1.55, 1.)[..., None]
        ctx.rgb[...] = ctx.rgb * (1 - mix) + np.array(mortar) * mix
        ctx.grain(amp=3.5, scale_px=2, height=.04, seed=seed + 1)

    base_plaster = DC._make_plaster_painter(seed)

    def plaster(ctx):
        base_plaster(ctx)
        ctx.gloss = .25

    a.cells["ceramic"].update(painter=ceramic, gloss=.27)
    a.cells["cream"].update(color=(181, 175, 162), painter=ceramic)
    a.cells["plaster"].update(color=(156, 149, 135) if shop02 else (170, 167, 158), painter=plaster)
    a.cells["wood"].update(color=(106, 86, 71))
    a.cells["roof_deck"].update(color=(107, 122, 111) if shop02 else (121, 123, 119))
    a.cells["door_metal"].update(color=(88, 94, 90))
    a.cells["equip_gray"].update(color=(162, 164, 157))
    a.cells["pipe_white"].update(color=(169, 166, 154))
    for region, color in {
        "gas_pipe": (164, 142, 95), "drain_pipe": (121, 123, 119),
        "vent_cap": (106, 110, 105), "ac_grill": (76, 79, 77),
        "repair": (151, 146, 135) if shop02 else (153, 150, 144),
    }.items():
        a.add(region, color=color, px=32, gloss=.23, emissive=None,
              painter=DC._solid(0 if region == "drain_pipe" else 2, .20, .25, seed))

    # Match the dry tile's world UV, then darken only the area under the fixture.
    def wet_cell(region, name, x, z, length, drop):
        config = a.cells[region].copy()
        dry = config.pop("painter")
        tile_w, tile_h = config["tile"]
        center_x, center_z = x % tile_w, z % tile_h

        def painter(ctx):
            dry(ctx)
            u, v = ctx.meters()
            dx = (u - center_x + tile_w / 2) % tile_w - tile_w / 2
            dz = (v - center_z + tile_h / 2) % tile_h - tile_h / 2
            noise = ctx.noise(4, 1., 2, seed + 42)
            edge = np.clip(1. - (dx / .09) ** 2 - (dz / (length / 2)) ** 2 + .12 * noise, 0., 1.)
            ctx.rgb -= drop * edge[..., None]

        a.add(name, painter=painter, **config)

    wet_cell("ceramic", "weather_sill", -5.56 if shop02 else -2.78, 3.00 if shop02 else 6.64,
             .42 if shop02 else .44, 13.)
    wet_cell("plaster", "weather_spout", -6.23 if shop02 else -6.44, 3.92 if shop02 else 5.40, .65, 10.)
    if not shop02:
        def repaired_tile(ctx):
            ceramic(ctx)
            u, v = ctx.meters()
            u, v = u % .16, v % .30
            inner = np.minimum(np.minimum(u, .16 - u), np.minimum(v, .30 - v))
            ctx.rgb += np.clip((inner - .0045) / .007, 0., 1.)[..., None] * (6., 6., 5.)

        a.add("ceramic_repair", **(a.cells["ceramic"] | {"painter": repaired_tile}))
    return a, graphics


def export_revision(name, build, signs):
    out = Path(K.out_dir_from_argv("output"))
    a, graphics = revision_atlas(name, signs, out)
    main, wins = build(a, graphics, 0)
    lod1, _ = build(a, graphics, 1)
    lod2, _ = build(a, graphics, 2)
    assert lod1.tri_count < main.tri_count / 2
    assert lod2.tri_count + 2 * len(wins.items) <= 500
    K.export_asset(name, 1, dict(main=main, lod1=lod1, lod2=lod2, windows=wins), a,
                   str(out), lod2_tex=512, lot=(2, 2), front_yard=2.0)


def revised_board(mb, graphics, name, x0, x1, z0, z1, *,
                  wall=0., offset=.012, depth=.09, stage=2, edge=.025, channel=0., blade=False):
    slots, masks = graphics
    board(mb, (slots, {}), name, x0, x1, z0, z1, wall=wall, offset=offset,
          depth=depth, stage=stage, edge=edge, blade=blade)
    if stage == 0 and channel:
        _channels(mb, masks[name], "letter_" + name, x0, x1, z0, z1, wall - offset - depth, channel)
    if stage != 2 and blade:
        for z in (z0 + .15, z1 - .15) if stage == 0 else ((z0 + z1) / 2,):
            K.axbox(mb, "y", wall, -1, (x0+x1)/2-.022, (x0+x1)/2+.022,
                    0., offset, z - .022, z + .022, "iron_dark")


def vent(mb, axis, wall, side, center, z, width, height):
    x0, x1 = center - width/2, center + width/2
    K.axbox(mb, axis, wall, side, x0, x1, -.003, .055, z, z + height, "vent_cap")
    K.paint(mb, axis, wall + side * .055, side, x0 + .025, x1 - .025,
            z + .027, z + height - .027, "louver")


def wall_weather(mb, side, wall, x, z, length, region):
    pts = K.face_pts("y", wall + side * .002, side, x - .13, x + .13, z - length / 2, z + length / 2)
    DC._world_tiled_rect(mb, pts, region)


def security_bars(mb, wall, center, z0, z1):
    for z in (z0, z1 - .03):
        K.axbox(mb, "y", wall, 1, center - .58, center + .58, .015, .045,
                z, z + .03, "iron_dark")
        for x in (center - .575, center + .575):
            K.axbox(mb, "y", wall, 1, x - .012, x + .012, -.003, .015,
                    z + .003, z + .027, "iron_dark")
    for i in range(6):
        x = center + .145 * (i - 2.5)
        K.axbox(mb, "y", wall, 1, x - .015, x + .015, .017, .049,
                z0 + .03, z1 - .03, "iron_dark")


def ac_bank(mb, wall, x, heights, cover_length, stage):
    for z in heights:
        K.axbox(mb, "y", wall, 1, x - .41, x + .41, .055, .365, z, z + .55, "equip_gray")
        K.paint(mb, "y", wall + .365, 1, x - .37, x + .37, z + .055, z + .495, "louver")
        if stage == 0:
            DC.add_oct_tube(mb, (x - .085, wall + .367, z + .27),
                           (x - .085, wall + .39, z + .27), .175, "ac_grill", n=12)
            for center in (x - .28, x + .28):
                DC.add_beam(mb, (center, wall + .01, z - .24), (center, wall + .27, z),
                            .015, .015, "iron_dark")
            K.axbox(mb, "y", wall, 1, x + .41, x + .51, .005, .058,
                    z + .14, z + .20, "pipe_white")
    if stage == 0:
        bottom = heights[0] + .07 - cover_length
        K.axbox(mb, "y", wall, 1, x + .51, x + .58, 0., .044,
                bottom, heights[-1] + .25, "pipe_white", skip=("back",))
        DC.add_oct_tube(mb, (x + .545, wall + .026, bottom),
                       (x + .545, wall + .026, .35), .012, "pipe_white", n=6)


def gas_meters(mb, wall, centers, z, length, *, toward_back=False):
    lo = centers[0] - .15 if toward_back else centers[-1] + .15 - length
    hi = lo + length
    for y in centers:
        K.axbox(mb, "x", wall, 1, y - .135, y + .135, .016, .166,
                z - .16, z + .16, "meter")
        DC.add_oct_tube(mb, (wall + .086, y, z + .16),
                       (wall + .086, y, z + .24), .020, "gas_pipe", n=6)
    DC.add_oct_tube(mb, (wall + .086, lo, z + .24), (wall + .086, hi, z + .24),
                   .020, "gas_pipe", n=6)


def downspout(mb, x, wall, top):
    """Ø100 mm, 관 바깥면에서 벽까지 50 mm(관 중심 100 mm), 브래킷 중심 피치 1.80 m."""
    radius, clearance, pitch = .05, .05, 1.80
    shaft = wall + clearance + radius
    # 같은 링을 공유하는 이음으로 출구를 수직 하향으로 돌린다.
    stations = ((shaft, top, 0.), (shaft, .43, 0.), (shaft + .02, .36, pi / 6),
                (shaft + .11, .22, pi / 6), (shaft + .13, .16, 0.), (shaft + .13, .09, 0.))
    rings = []
    for y, z, tilt in stations:
        rings.append([
            (x + radius * cos(k * pi / 4),
             y - radius * cos(tilt) * sin(k * pi / 4),
             z - radius * sin(tilt) * sin(k * pi / 4))
            for k in range(8)
        ])
    uv = mb.atlas.uv("drain_pipe")
    for a, b in zip(rings, rings[1:]):
        for i in range(8):
            j = (i + 1) % 8
            mb.quad((a[i], a[j], b[j], b[i]), uv, "drain_pipe")
    # 끝단 밑을 바라보면 그늘진 배수구처럼 보인다.
    for ring, region in ((rings[0][::-1], "drain_pipe"), (rings[-1], "iron_dark")):
        for i in range(1, 7):
            mb.tri((ring[0], ring[i], ring[i + 1]), mb.atlas.uv(region)[:3], region)

    for i in range(int((top - 1.45) / pitch) + 1):
        z = 1.0 + i * pitch
        DC.add_oct_tube(mb, (x, shaft, z - .018), (x, shaft, z + .018), .058, "iron_dark")
        K.axbox(mb, "y", wall, 1, x - .018, x + .018, -.002, .047, z - .014, z + .014, "iron_dark")


def roof_drain(mb, x, y, z):
    DC.add_oct_tube(mb, (x, y, z - .012), (x, y, z + .015), .075, "drain_pipe", n=12)
    for offset in (-.042, -.014, .014, .042):
        mb.box(x + offset - .005, x + offset + .005, y - .05, y + .05,
               z + .015, z + .02, "iron_dark", skip=("bottom",))
