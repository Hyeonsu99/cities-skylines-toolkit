"""새여울 세로타일 3점포 상가. 상세 근거는 building_spec_SaeyeoulShop03.yaml."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "saeyeoul-shop-02"))
from saeyeoul_shop_common import (
    DC, K, F_HEAD, F_GOTH, F_HDRM, awning, board, export, front, interior, lights,
    roof, sides, threshold, window,
)

NAME = "SaeyeoulShop03"
SIGNS = {
    "hair": (4.31, (189, 176, 199), (62, 48, 72), (110, 79, 126), "윤슬결 헤어", "커트   ·   펌   ·   염색", (
        ((.22, .63), (.43, .73), (.61, .57), (.69, .31), (.84, .28)),
        ((.20, .47), (.34, .52), (.48, .42), (.55, .26), (.72, .19)),
    ), "C:/Windows/Fonts/batang.ttc"),
    "rolls": (5.10, (46, 98, 104), (245, 228, 186), (213, 157, 91), "도톰말이 김밥",
              "즉석 꼬마김밥   /   포장", (
                  ((.18, .53), (.37, .32), (.68, .32), (.82, .48), (.67, .69), (.34, .69), (.18, .53)),
                  ((.40, .53), (.53, .43), (.65, .52), (.53, .61), (.40, .53)),
              ), F_HEAD),
    "realty": (5.03, (40, 67, 56), (224, 215, 174), (151, 173, 117), "모퉁잇집 부동산",
               "공인중개   /   주택 · 상가 임대", (
                   ((.16, .51), (.51, .25), (.83, .51)), ((.26, .48), (.26, .75), (.72, .75), (.72, .48)),
                   ((.47, .75), (.47, .57), (.61, .57)),
               ), F_GOTH),
    "vertical": (.29, (45, 70, 59), (239, 224, 186), (158, 181, 115), "부동산", "", (), F_GOTH),
    "small_vertical": (.47, (50, 108, 113), (243, 229, 191), (222, 167, 93), "김밥", "", (), F_HEAD),
    "wrap": (3.43, (89, 117, 87), (239, 230, 194), (182, 194, 143),
             "모퉁잇집 매물 안내", "상가   ·   주택   ·   전월세", (), F_HDRM),
    "corridor": (10.8, (69, 80, 76), (230, 221, 189), (141, 157, 116),
                 "2층 공용 복도    ·    좌측 계단", "", (), F_GOTH),
}

SHOPS = (
    ("hair", -5.41, -2.31, 2.47, 3.19, .68, "awning_navy"),
    ("rolls", -2.06, 1.87, 2.51, 3.28, .87, "awning_plum"),
    ("realty", 2.13, 6.00, 2.47, 3.24, .74, "awning_red"),
)
CORRIDOR_X = (-5.89, -4.21, -2.53, -.85, .83, 2.51, 4.19, 5.87)


def build(a, slots, stage):
    mb, wins = K.MeshBuilder(a, split_tiles=stage == 0), K.WindowSet()
    l, r, d = -6.82, 6.82, 11.65
    if stage == 2:
        mb.box(l, r, 0., d, 0., 10.0, "ceramic", skip=("bottom",))
        mb.box(l, r, -.13, 0., 3.30, 6.15, "spandrel")
        for x in CORRIDOR_X:
            K.paint(mb, "y", -.13, -1, x - .63, x + .63, 4.04, 5.36, "window_backing")
        for name, lo, hi, z0, z1, *_ in SHOPS:
            board(mb, slots, name, lo, hi, z0, z1)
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
    front(mb, wins, stage, 2.00, r, 0., 3.30, "plaster", [
        window(2.82, 1.00, .20, 2.21, 0, "door_glass"),
        window(4.08, 1.08, .94, 2.17, 0),
        window(5.30, 1.08, .94, 2.17, 0),
    ], sash="sash_dark", seed=4)

    front(mb, wins, stage, l, r, 3.30, 6.15, "ceramic", [
        window(x, 1.36, 4.03, 5.37, 1, panes=2) for x in CORRIDOR_X
    ], y=-.13, seed=5)
    front(mb, wins, stage, l, r, 6.15, 9.03, "ceramic", [
        window(x, 1.65, 6.93, 8.23, 2, panes=2) for x in (-5.22, -2.67, .12, 2.88, 5.39)
    ], seed=8)
    sides(mb, wins, stage, l, r, d, 9.03, (0., 3.30, 6.15))
    for x, side in ((l, -1), (r, 1)):
        mb.rect(K.face_pts("x", x, side, .09, .22, 3.30, 6.15), "ceramic")
    interior(mb, l + .43, r - .43, .38, d - .43, 8.83)
    roof(mb, l, r, 0., d, 9.03, 10.0)

    for name, lo, hi, z0, z1, projection, fabric in SHOPS:
        board(mb, slots, name, lo, hi, z0, z1, depth=.095, stage=stage,
              edge={"hair": .018, "rolls": .035, "realty": .026}[name])
        awning(mb, lo + .035, hi - .035, projection, z0 - .013, fabric, stage)
    for lo, hi in ((-6.72, -5.53), (-5.39, -4.18), (-1.96, -.78), (2.25, 3.40)):
        threshold(mb, lo, hi)
    board(mb, slots, "vertical", 6.19, 6.74, 6.53, 8.45, offset=.15, depth=.32,
          stage=stage, edge=.023, blade=True)
    board(mb, slots, "small_vertical", 6.20, 6.72, 5.38, 6.48, wall=-.13, offset=.04, depth=.25,
          stage=stage, edge=.022, blade=True)
    for z in (3.47, 5.58):
        K.axbox(mb, "y", -.13, -1, l + .12, r - .12, 0., .045, z, z + .11, "sash")
    K.axbox(mb, "y", -.13, -1, l + .19, r - .19, .006, .034, 3.59, 3.95, "spandrel")

    if stage == 0:
        lights(mb, (-5.13, -3.87, -2.56), 3.25)
        board(mb, slots, "wrap", 3.51, 5.88, .22, .91, depth=.018)
        board(mb, slots, "corridor", -5.99, -2.75, 3.62, 3.92, wall=-.13, offset=.034, depth=.004)
        for x in CORRIDOR_X:
            for offset in (-.43, -.25, .25, .43):
                K.axbox(mb, "y", -.13, -1, x + offset - .013, x + offset + .013,
                        -.088, -.050, 4.12, 4.59, "iron_dark")
            K.axbox(mb, "y", -.13, -1, x - .59, x + .59, -.046, -.029, 4.14, 4.18, "sash")
        for z in (5.53, 6.30, 6.77, 8.2):
            wall = -.13 if z < 6.15 else 0.
            K.axbox(mb, "y", wall, -1, 6.32, 6.58, 0., .17, z, z + .039, "iron_dark")
        for z in (.38, 1.23):
            DC.add_ac_unit(mb, "x", r, 1, .86, z, stage)
        DC.add_ac_unit(mb, "y", d, 1, 2.13, 6.48, stage)
        DC.add_downspout(mb, "y", d, 1, l + .38, .08, 9.73)
    return mb, wins


if __name__ == "__main__":
    export(NAME, build, (174, 163, 145), SIGNS)
