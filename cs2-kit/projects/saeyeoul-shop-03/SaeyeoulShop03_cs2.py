"""새여울 세로타일 3점포 상가. 상세 근거는 building_spec_SaeyeoulShop03.yaml."""
from pathlib import Path
import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "saeyeoul-shop-02"))
from saeyeoul_shop_common import (
    DC, K, F_HEAD, F_GOTH, F_HDRM, awning, board, front, interior, lights,
    roof, threshold, window,
)
from shop_revision import (
    ac_bank, downspout, export_revision, gas_meters, revised_board, roof_drain, security_bars, vent, wall_weather,
)

NAME = "SaeyeoulShop03"
SHUTTER = os.environ.get("SAEYEOUL03_SHUTTER") == "1"
SIGNS = {
    "hair": (3.05 / .62, (189, 176, 199), (62, 48, 72), (110, 79, 126), "윤슬결 헤어", "커트   ·   펌   ·   염색", (
        ((.22, .63), (.43, .73), (.61, .57), (.69, .31), (.84, .28)),
        ((.20, .47), (.34, .52), (.48, .42), (.55, .26), (.72, .19)),
    ), "C:/Windows/Fonts/batang.ttc"),
    "rolls": (3.69 / .72, (46, 98, 104), (226, 211, 172), (213, 157, 91), "도톰말이 김밥",
              "즉석 김밥   ·   포장", (
                  ((.18, .53), (.37, .32), (.68, .32), (.82, .48), (.67, .69), (.34, .69), (.18, .53)),
                  ((.40, .53), (.53, .43), (.65, .52), (.53, .61), (.40, .53)),
              ), F_HEAD),
    "realty": (3.60 / .70, (40, 67, 56), (224, 215, 174), (151, 173, 117), "모퉁잇집 부동산",
               "공인중개   ·   주택·상가 임대", (
                   ((.16, .51), (.51, .25), (.83, .51)), ((.26, .48), (.26, .75), (.72, .75), (.72, .48)),
                   ((.47, .75), (.47, .57), (.61, .57)),
               ), F_GOTH),
    "vertical": (.48 / 1.62, (45, 70, 59), (220, 208, 174), (158, 181, 115), "부동산", "", (), F_GOTH),
    "small_vertical": (.42 / 1.05, (50, 108, 113), (226, 211, 172), (213, 157, 91), "김밥", "", (), F_HEAD),
    "wrap": (2.05 / .48, (58, 83, 66), (224, 215, 174), (151, 173, 117),
             "모퉁잇집 매물 안내", "상가   ·   주택   ·   전월세", (), F_HDRM),
    "corridor": (2.45 / .24, (69, 80, 76), (220, 211, 179), (141, 157, 116),
                 "2층 공용 복도   ·   좌측 계단", "", (), F_GOTH),
}

SHOPS = (
    ("hair", -5.43, -2.38, 2.59, 3.21, .68, "awning_navy", .065, .018),
    ("rolls", -2.06, 1.63, 2.54, 3.26, .87, "awning_plum", .095, .029),
    ("realty", 1.99, 5.59, 2.56, 3.26, .74, "awning_red", .09, .024),
)
CORRIDOR_X = (-5.89, -4.29, -2.69, -1.09, .51, 2.11, 3.71, 5.31)
CORRIDOR_Y = .115
UPPER_X = (-5.22, -2.67, .12, 2.88, 5.16)


def service_walls(mb, wins, stage, l, r, d):
    floors = (0., 3.30, 6.15)
    for x, side in ((l, -1), (r, 1)):
        holes = [window(y, 1.12, z + .90, z + 2., f)
                 for f, z in enumerate(floors) for y in (2.27, d - 1.87)]
        DC.add_recessed_wall(mb, wins, "x", x, side, .22, d - .22, 0., 9.03, "plaster", holes, stage)
        inner = x - side * .22
        a, b = sorted((x, inner))
        mb.box(a, b, 0., .22, 3.30, 6.15, "ceramic",
               skip=("back", "top", "bottom", "right" if side < 0 else "left"))
        mb.rect(K.face_pts("x", inner, -side, 0., CORRIDOR_Y, 3.30, 6.15), "ceramic")
    x = l + .70
    core = [window(x, .95, .12, 2.22, 0, "door_solid", 3)]
    core += [window(x, .60, z, z + .95, f) for f, z in ((1, 4.24), (2, 7.09))]
    DC.add_recessed_wall(mb, wins, "y", d, 1, l, l + 1.35, 0., 9.03, "plaster", core, stage, 23)
    rear = [window(x, 1.12, z + .90, z + 2., f)
            for f, z in enumerate(floors) for x in (l + 2.78, r - 1.65)]
    DC.add_recessed_wall(mb, wins, "y", d, 1, l + 1.35, r, 0., 9.03, "plaster", rear, stage, 24)


def roof_stairs(mb, stage, l, d):
    x, y, z = l + .62, d - 2.72, 9.03
    if stage == 2:
        mb.box(x, x + 1.8, y, y + 2.1, 10., z + 1.45, "plaster", skip=("bottom",))
        return
    mb.box(x, x + 1.8, y, y + 2.1, z, z + 1.37, "plaster", skip=("bottom", "top"))
    mb.box(x - .04, x + 1.84, y - .04, y + 2.14, z + 1.37, z + 1.45, "spandrel")
    K.axbox(mb, "y", y, -1, x + .41, x + 1.39, .003, .05, z + .028, z + 1.31, "sash_dark")
    K.axbox(mb, "y", y, -1, x + .46, x + 1.34, .051, .066, z + .065, z + 1.25, "door_metal")
    if stage == 0:
        K.axbox(mb, "y", y, -1, x + 1.13, x + 1.28, .068, .103, z + .77, z + .80, "stainless")


def shutter(mb, slots, stage):
    x0, x1, z0, z1 = 3.49, 5.96, .25, 2.18
    K.axbox(mb, "y", 0., -1, x0, x1, 0., .048, z0, z1, "door_metal", skip=("back",))
    for x in (x0 - .05, x1):
        K.axbox(mb, "y", 0., -1, x, x + .05, 0., .074, z0, z1, "sash_dark")
    K.axbox(mb, "y", 0., -1, x0 - .06, x1 + .06, 0., .15, z1 + .001, z1 + .17, "equip_gray")
    if stage == 0:
        for i in range(1, 21):
            z = z0 + i * .09
            K.axbox(mb, "y", 0., -1, x0 + .002, x1 - .002, .048, .055, z, z + .009,
                    "sash", skip=("back",))
    board(mb, slots, "wrap", 3.70, 5.75, 1.13, 1.61, offset=.058, depth=.004)


def build(a, slots, stage):
    mb, wins = K.MeshBuilder(a, split_tiles=stage == 0), K.WindowSet()
    l, r, d = -6.82, 6.82, 11.65
    if stage == 2:
        mb.box(l, r, 0., d, 0., 10., "plaster", skip=("bottom", "front"))
        for low, high in ((0., 3.30), (6.15, 10.)):
            mb.rect(K.face_pts("y", 0., -1, l, r, low, high), "ceramic")
        mb.rect(K.face_pts("y", 0., -1, l, r, 3.30, 6.15), "spandrel")
        for x in CORRIDOR_X:
            K.paint(mb, "y", 0., -1, x - .63, x + .63, 4.04, 5.36, "window_backing")
        for name, lo, hi, z0, z1, *_ in SHOPS:
            board(mb, slots, name, lo, hi, z0, z1)
        if SHUTTER:
            K.axbox(mb, "y", 0., -1, 3.49, 5.96, 0., .048, .25, 2.18, "door_metal", skip=("back",))
            board(mb, slots, "wrap", 3.70, 5.75, 1.13, 1.61, offset=.048, depth=.004)
        roof_stairs(mb, stage, l, d)
        return mb, wins

    front(mb, wins, stage, l, -5.48, 0., 3.30, "ceramic", [
        window(-6.14, 1.00, .20, 2.31, 0, "door_entry", 3),
    ], sash="sash_dark")
    front(mb, wins, stage, -5.48, -2.19, 0., 3.30, "cream", [
        window(-4.78, 1.00, .20, 2.23, 0, "door_glass"),
        window(-3.22, 1.40, .84, 2.17, 0),
    ], seed=2)
    front(mb, wins, stage, -2.19, 2.00, 0., 3.30, "ceramic", [
        window(-1.37, 1.02, .20, 2.21, 0, "door_glass"),
        window(.44, 1.72, .83, 2.20, 0),
    ], sash="blue_frame", seed=3)
    realty_openings = [window(2.82, 1.00, .20, 2.21, 0, "door_glass")]
    if not SHUTTER:
        realty_openings += [
            window(4.08, 1.08, .94, 2.17, 0),
            window(5.30, 1.08, .94, 2.17, 0),
        ]
    front(mb, wins, stage, 2.00, r, 0., 3.30, "plaster", realty_openings, sash="sash_dark", seed=4)
    if SHUTTER:
        shutter(mb, slots, stage)

    front(mb, wins, stage, l + .22, r - .22, 3.30, 6.15, "ceramic", [
        window(x, 1.36, 4.03, 5.37, 1, panes=2) for x in CORRIDOR_X
    ], y=CORRIDOR_Y, seed=5)
    for item in wins.items:
        if item["floor"] == 1 and item["pts"][0][1] < .30:
            item["pts2"] = [(x, -.025, z) for x, _, z in item["pts2"]]
    upper_start = len(mb.faces)
    front(mb, wins, stage, l, r, 6.15, 9.03, "ceramic", [
        window(x, 1.65, 6.93, 8.23, 2, panes=2) for x in UPPER_X
    ], seed=8)
    if stage == 0:
        for face, tag in zip(mb.faces[upper_start:], mb.tags[upper_start:]):
            if tag == "concrete_light":
                for i in face:
                    x, y, z = mb.verts[i]
                    if y < -.042:
                        mb.verts[i] = x, -.042, z
    service_walls(mb, wins, stage, l, r, d)
    interior(mb, l + .43, r - .43, .38, d - .43, 8.83)
    roof(mb, l, r, 0., d, 9.03, 10.0)
    roof_stairs(mb, stage, l, d)
    ac_bank(mb, d, .67, (3.49, 6.34), .64, stage)

    for name, lo, hi, z0, z1, projection, fabric, depth, edge in SHOPS:
        revised_board(mb, slots, name, lo, hi, z0, z1, depth=depth, stage=stage,
                      edge=edge, channel=.025 if name == "realty" else 0.)
        awning(mb, lo + .035, hi - .035, projection, z0 - .013, fabric, stage)
    for lo, hi in ((-6.72, -5.53), (-5.39, -4.18), (-1.96, -.78), (2.25, 3.40)):
        if stage == 0:
            threshold(mb, lo, hi)
        else:
            mb.box(lo, hi, -.34, -.004, 0., .18, "concrete_light", skip=("bottom",))
    revised_board(mb, slots, "vertical", 6.26, 6.74, 6.58, 8.20, offset=.23,
                  depth=.11, stage=stage, edge=.023, blade=True)
    revised_board(mb, slots, "small_vertical", 6.29, 6.71, 5.25, 6.30, wall=CORRIDOR_Y, offset=.24,
                  depth=.10, stage=stage, edge=.022, blade=True)
    K.axbox(mb, "y", CORRIDOR_Y, -1, l + .12, r - .12, 0., .03, 3.47, 3.54, "sash")
    K.axbox(mb, "y", CORRIDOR_Y, -1, l + .19, r - .19, 0., .025, 3.59, 3.95, "spandrel")
    for x0, x1, top, region in (
        (-5.47, -5.39, .19, "concrete_light"), (-4.17, -2.25, .23, "concrete_light"),
        (-2.15, -1.96, .16, "spandrel"), (-.77, 1.94, .18, "spandrel"),
        (2.02, 2.25, .21, "sash_dark"), (3.40, 6.69, .21, "sash_dark"),
    ):
        K.axbox(mb, "y", 0., -1, x0, x1, 0., .042, 0., top, region, skip=("bottom", "back"))

    if stage == 0:
        lights(mb, (-5.06, -3.91, -2.78), 3.26)
        if not SHUTTER:
            board(mb, slots, "wrap", 3.61, 5.66, .31, .79, offset=.003, depth=.005)
        board(mb, slots, "corridor", -5.99, -3.54, 3.62, 3.86, wall=CORRIDOR_Y, offset=.028, depth=.004)
        for x in CORRIDOR_X:
            for offset in (-.36, .36):
                K.axbox(mb, "y", CORRIDOR_Y, -1, x + offset - .013, x + offset + .013,
                        -.075, -.057, 4.13, 4.49, "iron_dark")
            K.axbox(mb, "y", CORRIDOR_Y, -1, x - .59, x + .59, -.038, -.018, 4.11, 4.13, "sash")
        for z in (.38, 1.23):
            DC.add_ac_unit(mb, "x", r, 1, .86, z, stage)
        downspout(mb, r - .38, d, 9.73)
        security_bars(mb, d, l + 2.78, 1.02, 1.90)
        mb.box(l + .19, l + 1.22, d, d + .31, 0., .115, "concrete_light", skip=("bottom", "front"))
        vent(mb, "x", l, -1, d - .95, 2.24, .45, .25)
        K.paint(mb, "x", l, -1, d - 1.38, d - .88, .23, .58, "repair")
        gas_meters(mb, r, (d - 3.12, d - 2.74), 1.04, 1.02)
        K.axbox(mb, "x", r, 1, d - .89, d - .57, -.003, .13, 1.43, 1.85, "equip_gray")
        for x in (-2.78, 2.34):
            wall_weather(mb, -1, 0., x, 6.64, .45, "weather_sill")
        wall_weather(mb, 1, d, 6.44, 5.40, .66, "weather_spout")
        for ix, iz in (
            (-39, 29), (-30, 28), (-20, 22), (-14, 28), (-9, 29), (-3, 21),
            (4, 29), (9, 28), (12, 22), (21, 29), (29, 28), (35, 22),
        ):
            DC._world_tiled_rect(mb, K.face_pts("y", -.002, -1, ix * .16, (ix + 1) * .16,
                                               iz * .30, (iz + 1) * .30), "ceramic_repair")
        roof_drain(mb, -3.88, d - .50, 9.03)
        roof_drain(mb, 5.88, d - .50, 9.03)
    return mb, wins


if __name__ == "__main__":
    export_revision(NAME, build, SIGNS)
