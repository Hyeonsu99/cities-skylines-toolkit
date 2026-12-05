"""새여울 먹자·PC방 코너 근린상가."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "saeyeoul-shop-02"))
from saeyeoul_shop_common import (
    DC, F_GOTH, F_HDRM, F_HEAD, K, KX, atlas, awning, board, interior, lights,
    roof, threshold, window,
)

NAME = "SaeyeoulShop04"
LEFT, RIGHT, DEPTH = -9.2, 9.2, 12.1
FLOORS = (0., 3.60, 6.70, 9.80)
EAVES, TOP = 12.90, 13.64
FIRE = (
    ((.20, .67), (.30, .78), (.68, .78), (.80, .67), (.20, .67)),
    ((.42, .58), (.33, .44), (.52, .23), (.49, .43), (.64, .37), (.67, .50), (.58, .58)),
)
CONTROLLER = (
    ((.18, .58), (.26, .35), (.74, .35), (.82, .58), (.73, .67), (.60, .53),
     (.40, .53), (.27, .67), (.18, .58)),
    ((.29, .45), (.43, .45)), ((.36, .38), (.36, .52)), ((.64, .45), (.72, .45)),
)
SIGNS = {
    "grill": (6.45, (215, 171, 81), (112, 57, 54), (170, 93, 57),
              "골목숯판 닭갈비", "철판 닭갈비    ·    볶음밥", FIRE, F_HEAD),
    "snack": (5.9, (57, 59, 56), (222, 171, 108), (179, 112, 68),
              "한모금 분식", "떡볶이   /   튀김   /   포장", (
                  ((.20, .52), (.31, .69), (.67, .69), (.80, .52), (.20, .52)),
                  ((.39, .43), (.56, .24)), ((.56, .45), (.71, .27)),
              ), "C:/Windows/Fonts/HMKMMAG.TTF"),
    "pc": (7.1, (54, 62, 77), (200, 221, 225), (100, 157, 173),
           "2F  모퉁픽 PC", "게임석   ·   팀 좌석   ·   좌측 계단", CONTROLLER, F_GOTH),
    "studio": (8.5, (172, 157, 187), (64, 47, 76), (111, 76, 139),
               "3F  틈새움 운동실", "체형운동    /    1:1 수업", (
                   ((.23, .68), (.49, .27), (.77, .68)), ((.34, .55), (.64, .55)),
               ), "C:/Windows/Fonts/batang.ttc"),
    "wrap": (9.6, (79, 103, 119), (208, 220, 216), (118, 154, 163),
             "모퉁픽   /   TEAM PLAY", "", CONTROLLER, F_HDRM),
    "directory": (6., (67, 76, 73), (220, 214, 179), (139, 153, 120),
                  "2 · 3 · 4층 입구", "", (), F_GOTH),
    "blade_pc": (.28, (55, 78, 105), (218, 225, 210), (115, 158, 179), "2FPC", "", (), F_GOTH),
    "blade_studio": (.32, (120, 93, 145), (228, 215, 201), (164, 133, 179), "3층운동", "", (), F_HDRM),
    "blade_grill": (.30, (187, 132, 66), (81, 44, 40), (153, 76, 53), "닭갈비", "", (), F_HEAD),
}


def street_sign(mb, graphics, name, lo, hi, bottom, top, stage, *, side=False, **kwargs):
    # 정면 간판 모듈을 우측 도로면으로 90도 돌려 UV와 글자 돌출 방향을 함께 유지한다.
    first = len(mb.verts)
    board(mb, graphics, name, lo, hi, bottom, top, stage=stage, **kwargs)
    if side:
        mb.verts[first:] = [(RIGHT - y, x, z) for x, y, z in mb.verts[first:]]


def signs(mb, graphics, stage):
    put = (
        ("grill", .54, RIGHT + .008, 2.53, 3.73, .146, .038, False),
        ("grill", -.145, 7.45, 2.53, 3.73, .146, .038, True),
        ("snack", -6.62, -.30, 2.66, 3.55, .105, .026, False),
        ("pc", -.14, 8.81, 5.62, 6.59, .119, .030, False),
        ("pc", .32, 7.55, 5.63, 6.59, .103, .024, True),
        ("studio", -6.72, 2.09, 8.64, 9.61, .044, .013, False),
    )
    for name, lo, hi, z0, z1, depth, edge, side in put:
        street_sign(mb, graphics, name, lo, hi, z0, z1, stage, side=side, depth=depth, edge=edge)
    if stage == 2:
        return
    for name, z0, z1, depth in (
        ("blade_grill", 3.95, 5.63, .54),
        ("blade_pc", 6.79, 8.59, .62),
        ("blade_studio", 9.87, 11.52, .46),
    ):
        street_sign(mb, graphics, name, 8.61, 9.10, z0, z1, stage,
                    depth=depth, edge=.021, offset=.18, blade=True)
        for z in (z0 + .12, z1 - .18):
            K.axbox(mb, "y", 0., -1, 8.76, 8.95, 0., .19, z, z + .05, "iron_dark")
    if stage == 0:
        street_sign(mb, graphics, "directory", -8.91, -6.94, 2.49, 2.83, stage, depth=.027)
        for lo, hi, side in ((.70, 7.71, False), (.49, 7.27, True)):
            street_sign(mb, graphics, "wrap", lo, hi, 3.95, 4.45, stage, side=side, depth=.006)
        for x in (-6.62, 1.98):
            K.axbox(mb, "y", 0., -1, x, x + .040, .005, .033, 8.57, 9.68, "stainless")


def build(a, graphics, stage):
    mb, wins = K.MeshBuilder(a, split_tiles=stage == 0), K.WindowSet()
    l, r, d = LEFT, RIGHT, DEPTH
    if stage == 2:
        mb.box(l, r, 0., d, 0., EAVES, "plaster", skip=("bottom", "top"))
        roof(mb, l, r, 0., d, EAVES, TOP)
        signs(mb, graphics, stage)
        return mb, wins

    # 오른쪽 골목의 출입구는 코너 음식점으로 이어지고 공용 계단은 정면 왼쪽에 둔다.
    front_ground = [
        window(-7.92, 1.15, .20, 2.33, 0, "door_entry"),
        window(-5.70, 1.06, .20, 2.22, 0, "door_glass"),
        window(-3.96, 1.27, .85, 2.18, 0), window(-1.85, 1.28, .85, 2.18, 0),
        window(1.61, 1.28, .83, 1.95, 0), window(3.34, 1.28, .83, 1.95, 0),
        window(5.09, 1.26, .83, 1.95, 0), window(7.09, 1.18, .20, 2.20, 0, "door_glass"),
    ]
    right_ground = [
        window(1.55, 1.18, .20, 2.22, 0, "door_glass"),
        window(3.50, 1.24, .85, 2.08, 0), window(5.48, 1.20, .85, 2.08, 0),
    ]
    faces = (
        ("y", 0., -1, l, r, front_ground, (-7.92, -5.14, -2.34, .68, 3.58, 6.52)),
        ("x", r, 1, .22, d - .22, right_ground, (1.58, 4.05, 6.51, 9.82)),
        ("y", d, 1, l, r, (), (-6.03, -1.85, 3.38, 7.01)),
        ("x", l, -1, .22, d - .22, (), (2.23, 6.51, 9.90)),
    )
    for i, (axis, c, side, lo, hi, ground, bays) in enumerate(faces):
        DC.add_recessed_wall(mb, wins, axis, c, side, lo, hi, 0., FLOORS[1], "granite",
                             ground, stage, 40 + i, sash_reg="sash_dark")
        for floor, z in enumerate(FLOORS[1:], 1):
            sill = .90 if floor == 1 else .68
            head = 1.87 if floor == 1 else 1.92
            holes = [window(x, 1.31 if i < 2 else 1.10, z + sill, z + head, floor, panes=2)
                     for x in bays]
            DC.add_recessed_wall(mb, wins, axis, c, side, lo, hi, z, z + 3.1,
                                 "stone" if i < 2 else "plaster", holes, stage, 50 + i,
                                 sash_reg="sash_dark")
            K.axbox(mb, axis, c, side, lo, hi, 0., .056, z + .095, z + .20, "spandrel")
        K.axbox(mb, axis, c, side, lo, hi, 0., .055, .035, .185, "granite")
    interior(mb, l + .42, r - .42, .42, d - .42, EAVES - .19)
    roof(mb, l, r, 0., d, EAVES, TOP)
    mb.box(-7.65, -3.22, 7.42, 10.69, EAVES, EAVES + .54, "plaster", skip=("bottom",))
    mb.box(-7.72, -3.15, 7.35, 10.76, EAVES + .54, EAVES + .65, "spandrel", skip=("bottom",))

    signs(mb, graphics, stage)
    awning(mb, -6.52, -.38, .74, 2.64, "awning_navy", stage)
    for lo, hi in ((-8.73, -7.10), (-6.34, -5.06), (6.38, 7.81)):
        threshold(mb, lo, hi)
    for o0, o1, z in ((.004, .25, .196), (.25, .48, .10)):
        K.axbox(mb, "x", r, 1, .83, 2.27, o0, o1, 0., z, "concrete_light", skip=("bottom",))

    if stage == 0:
        lights(mb, (1.31, 3.43, 5.55, 7.67), 3.90)
        lights(mb, (-6.13, -3.55, -1.00), 3.59)
        first = len(mb.verts)
        lights(mb, (1.25, 3.68, 6.11), 3.90)
        mb.verts[first:] = [(r - y, x, z) for x, y, z in mb.verts[first:]]
        for x in (1.12, 1.98, 2.84, 3.70, 4.56, 5.42, 6.28):
            K.axbox(mb, "y", 0., -1, x - .235, x + .235, .0, .08, 2.04, 2.47, "equip_gray")
            DC.add_oct_tube(mb, (x, -.081, 2.255), (x, -.107, 2.255), .154, "iron_dark", n=12)
            K.axbox(mb, "y", 0., -1, x - .21, x + .21, .112, .135, 2.237, 2.273, "louver")
        for pos, height in ((8.62, .31), (9.58, .31), (9.58, 1.13)):
            DC.add_ac_unit(mb, "x", r, 1, pos, height, stage)
        DC.add_downspout(mb, "x", r, 1, 11.45, .12, EAVES - .14)
    return mb, wins


def export():
    out = Path(K.out_dir_from_argv("output"))
    cache = out.parent / "work" / f"{NAME}_sign_graphics.npz"
    a, graphics = atlas(4, (143, 143, 135), SIGNS, cache,
                        channel_names=("grill", "snack", "pc", "studio"), window_emissive=None)

    def stone(ctx):
        ctx.joints(cols=2, rows=2, width_m=.009, depth=.24, darken=.24, tone=8, seed=42)
        ctx.grain(amp=4., scale_px=2, height=.085, seed=43)

    a.add("stone", color=(162, 161, 153), px=256, tile=(2.3, 1.55), gloss=.25, painter=stone)
    a.add("granite", color=(96, 89, 85), px=192, tile=(1.28, 1.20),
          gloss=.31, painter=KX.stone_trim(4))
    main, windows = build(a, graphics, 0)
    lod1, _ = build(a, graphics, 1)
    lod2, _ = build(a, graphics, 2)
    assert lod1.tri_count < main.tri_count / 2
    assert lod2.tri_count + len(windows.items) * 2 <= 500
    K.export_asset(NAME, 1, dict(main=main, lod1=lod1, lod2=lod2, windows=windows), a,
                   str(out), lod2_tex=512, lot=(3, 2), front_yard=2.0)


if __name__ == "__main__":
    export()
