"""새여울 2층 복싱·음식 생활상가. 상세 근거는 building_spec_SaeyeoulShop02.yaml."""
from math import cos, pi, sin
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from saeyeoul_shop_common import (
    DC, K, F_HEAD, F_GOTH, F_HDRM, board, export, front, interior, lights,
    roof, sides, threshold, window,
)

NAME = "SaeyeoulShop02"
SIGNS = {
    "boxing": (7.65, (111, 43, 43), (241, 225, 192), (216, 152, 75),
               "여울링 복싱관", "생활 복싱   /   미트 훈련   /   초급반", (
                   ((.22, .62), (.33, .35), (.61, .26), (.78, .39), (.69, .58), (.43, .76), (.22, .62)),
                   ((.43, .53), (.59, .47), (.63, .59)),
               ), F_GOTH),
    "jump": (5.0, (225, 183, 80), (43, 50, 41), (106, 125, 65), "모아뜀 점핑",
             "점핑 다이어트   /   그룹 운동", (
                 ((.21, .61), (.36, .37), (.49, .60), (.65, .31), (.79, .52)),
             ), F_HEAD),
    "food": (5.2, (223, 210, 181), (107, 46, 36), (139, 72, 53), "온담면실",
             "불향 짬뽕   ·   손만두", (
                 ((.20, .48), (.32, .68), (.68, .68), (.80, .48), (.20, .48)),
                 ((.42, .38), (.51, .22)), ((.56, .38), (.64, .22)),
             ), "C:/Windows/Fonts/batang.ttc"),
    "vertical": (.41, (94, 45, 45), (241, 225, 188), (210, 148, 74), "복싱", "", (), F_GOTH),
    "entry": (.58, (207, 165, 78), (51, 49, 36), (88, 104, 60), "입구", "", (), F_HEAD),
    "boxing_wrap": (1.48, (55, 48, 44), (232, 191, 124), (157, 67, 53),
                    "복싱 교실", "기초반   ·   체력반", (), F_GOTH),
    "banner": (3.07, (217, 205, 176), (112, 51, 45), (158, 89, 66),
               "여울링 새 회원 모집", "줄넘기   ·   미트   ·   기초 체력", (), F_HDRM),
}


def stair_arch(mb, lo, hi, y):
    """상단 타일 벽의 개구부와 안쪽 반원 청회 채광창."""
    cx, r, spring, bottom, top = -5.44, .63, 7.89, 7.58, 8.73
    arc = [(cx - r * cos(i * pi / 12), spring + r * sin(i * pi / 12)) for i in range(13)]
    opening = [(cx - r, bottom), (cx + r, bottom), *reversed(arc)]
    for x0, x1 in ((lo, cx - r), (cx + r, hi)):
        mb.rect(K.face_pts("y", y, -1, x0, x1, bottom, top), "ceramic")
    for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
        uv = mb.atlas.uv_tile("ceramic", x1 - x0, top - (z0 + z1) / 2)
        mb.quad([(x0, y, z0), (x1, y, z1), (x1, y, top), (x0, y, top)], uv, "ceramic")
    inset = y + .10
    uv = mb.atlas.uv("window_backing")
    for i, (x0, z0) in enumerate(opening):
        x1, z1 = opening[(i + 1) % len(opening)]
        mb.tri([(cx, inset, spring), (x0, inset, z0), (x1, inset, z1)], uv[:3], "window_backing")
        # 깊이 면을 개구부 안으로 향하게 한다.
        if i != 0:  # 하부 타일 벽의 상단이 창대다.
            mb.rect([(x0, y, z0), (x1, y, z1), (x1, inset, z1), (x0, inset, z0)], "sash_dark")
    K.axbox(mb, "y", inset, -1, cx - .028, cx + .028, .008, .029, bottom, spring + r - .01, "sash")
    K.axbox(mb, "y", inset, -1, cx - r + .01, cx + r - .01, .010, .025, spring - .025, spring + .012, "sash")


def build(a, slots, stage):
    mb, wins = K.MeshBuilder(a, split_tiles=stage == 0), K.WindowSet()
    l, j, r, d, y, td = -6.65, -4.20, 6.65, 11.15, -.53, 3.35
    if stage == 2:
        mb.box(j, r, 0., d, 0., 7.8, "ceramic", skip=("bottom", "front"))
        mb.box(l, j, y, td, 0., 9.2, "ceramic", skip=("bottom",))
        for z0, z1, material in ((0., 2.66, "ceramic"), (2.66, 5.65, "wood"), (5.65, 7.8, "ceramic")):
            mb.rect(K.face_pts("y", 0., -1, j, r, z0, z1), material)
        board(mb, slots, "boxing", -3.95, 6.38, 4.97, 6.32, offset=0.)
        board(mb, slots, "jump", -3.95, .65, 2.55, 3.47, offset=0.)
        board(mb, slots, "food", 1.74, 6.40, 2.59, 3.49, offset=0.)
        K.paint(mb, "y", y, -1, -6.09, -4.79, 7.52, 8.52, "window_backing")
        return mb, wins

    front(mb, wins, stage, j, r, 0., 2.52, "ceramic", (
        window(-3.18, 1.07, .20, 2.25, 0, "door_glass"),
        window(-1.82, 1.06, 1.10, 2.24, 0),
        window(2.75, 1.37, .88, 2.24, 0), window(4.39, 1.09, .20, 2.25, 0, "door_glass"),
        window(5.82, 1.13, .88, 2.25, 0),
    ), sash="sash_dark")
    front(mb, wins, stage, j, r, 2.52, 5.58, "wood", [
        window(x, 1.42, 3.66, 4.83, 1) for x in (-3.07, -1.02, 1.1, 3.24, 5.42)
    ], sash="sash_dark", seed=3)
    front(mb, wins, stage, j, r, 5.58, 6.71, "ceramic")
    sides(mb, wins, stage, j, r, d, 6.71, (0., 3.4), left_start=td)
    interior(mb, j + .48, r - .43, .43, d - .43, 6.51)
    roof(mb, j, r, 0., d, 6.71, 7.8)

    front(mb, wins, stage, l, j, 0., 7.58, "ceramic", [
        window(-5.44, 1.07, .20, 2.38, 0, "door_entry", 3),
        window(-5.44, 1.04, 3.28, 4.77, 1), window(-5.44, 1.04, 5.27, 6.83, 1),
    ], y=y, sash="sash_dark", seed=6)
    stair_arch(mb, l, j, y)
    for x, side in ((l, -1), (j, 1)):
        mb.rect(K.face_pts("x", x, side, y, y + .22, 7.58, 8.73), "ceramic")
    for axis, c, side, lo, hi in (
        ("x", l, -1, y + .22, td - .22), ("x", j, 1, y + .22, 0.),
        ("y", td, 1, l, j), ("x", j, 1, 0., td - .22),
    ):
        base = 6.71 if axis == "x" and c == j and lo == 0. else 0.
        DC.add_recessed_wall(mb, wins, axis, c, side, lo, hi, base, 8.73, "ceramic", (), stage)
    roof(mb, l, j, y, td, 8.73, 9.2)
    interior(mb, l + .36, j - .30, y + .41, td - .37, 8.54)

    board(mb, slots, "boxing", -3.95, 6.38, 4.97, 6.32, depth=.17, stage=stage, edge=.044)
    board(mb, slots, "jump", -3.95, .65, 2.55, 3.47, depth=.13, stage=stage, edge=.025)
    board(mb, slots, "food", 1.74, 6.40, 2.59, 3.49, depth=.11, stage=stage, edge=.032)
    board(mb, slots, "vertical", -6.62, -6.02, 4.87, 6.33, wall=y, offset=.12, depth=.24,
          stage=stage, edge=.023, blade=True)
    board(mb, slots, "entry", -6.58, -6.03, 3.83, 4.79, wall=y, offset=.10, depth=.20,
          stage=stage, edge=.019)
    for lo, hi, wall in ((-6.07, -4.81, y), (-3.81, -2.56, 0.), (3.75, 5.02, 0.)):
        threshold(mb, lo, hi, wall)
    if stage == 0:
        lights(mb, [-3.5, -1.66, .18, 2.02, 3.86, 5.70], 6.44)
        board(mb, slots, "boxing_wrap", -2.39, -1.25, .25, 1.02, depth=.018)
        board(mb, slots, "banner", -.99, 1.74, 1.27, 2.16, offset=.064, depth=.016)
        for z in (1.23, 2.19):
            K.axbox(mb, "y", 0., -1, -1.03, 1.78, .045, .10, z, z + .028, "iron_dark")
        for x in (-.995, 1.748):
            K.axbox(mb, "y", 0., -1, x, x + .026, .040, .103, 1.26, 2.19, "iron_dark")
        for z in (4.00, 4.56, 5.08, 6.11):
            K.axbox(mb, "y", y, -1, -6.47, -6.18, 0., .14, z, z + .044, "iron_dark")
        K.axbox(mb, "y", y, -1, -4.83, -4.30, .018, .15, .95, 1.57, "meter")
        DC.add_oct_tube(mb, (-4.44, y - .09, .25), (-4.44, y - .09, .95), .024, "pipe_white", n=6)
        DC.add_ac_unit(mb, "x", r, 1, 4.9, 3.62, stage)
        DC.add_downspout(mb, "y", d, 1, r - .36, .08, 7.53)
        mb.box(j + .08, j + 1.95, 1.10, 3.16, 8.42, 8.49, "spandrel")
        for x in (j + 1.73, j + .27):
            mb.box(x, x + .05, 3.02, 3.08, 6.73, 8.42, "iron_dark")
    return mb, wins


if __name__ == "__main__":
    export(NAME, build, (149, 135, 121), SIGNS)
