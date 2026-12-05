"""새여울 2층 복싱·음식 생활상가. 상세 근거는 building_spec_SaeyeoulShop02.yaml."""
from math import cos, pi, sin
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from saeyeoul_shop_common import (
    DC, K, F_HEAD, F_GOTH, F_HDRM, board, front, interior, lights,
    roof, sides, threshold, window,
)
from shop_revision import (
    ac_bank, downspout, export_revision, gas_meters, revised_board, roof_drain, security_bars, vent, wall_weather,
)

NAME = "SaeyeoulShop02"
SIGNS = {
    "boxing": (9.9 / 1.21, (111, 43, 43), (223, 210, 178), (216, 152, 75),
               "여울링 복싱관", "생활 복싱   ·   기초반", (
                   ((.22, .62), (.33, .35), (.61, .26), (.78, .39), (.69, .58), (.43, .76), (.22, .62)),
                   ((.43, .53), (.59, .47), (.63, .59)),
               ), F_GOTH),
    "jump": (4.4 / .78, (216, 177, 82), (43, 50, 41), (106, 125, 65), "모아뜀 점핑",
             "그룹 운동   ·   체력반", (
                 ((.21, .61), (.36, .37), (.49, .60), (.65, .31), (.79, .52)),
             ), F_HEAD),
    "food": (4.5 / .78, (216, 204, 176), (98, 53, 45), (139, 72, 53), "온담면실",
             "짬뽕   ·   손만두", (
                 ((.20, .48), (.32, .68), (.68, .68), (.80, .48), (.20, .48)),
                 ((.42, .38), (.51, .22)), ((.56, .38), (.64, .22)),
             ), "C:/Windows/Fonts/batang.ttc"),
    "vertical": (.48 / 1.37, (94, 45, 45), (223, 210, 178), (210, 148, 74), "복싱", "", (), F_GOTH),
    "entry": (.38 / .78, (207, 165, 78), (51, 49, 36), (88, 104, 60), "입구", "", (), F_HEAD),
    "boxing_wrap": (1 / .52, (55, 48, 44), (232, 191, 124), (157, 67, 53),
                    "복싱 교실", "기초반   ·   체력반", (), F_GOTH),
    "banner": (2.4 / .70, (217, 205, 176), (112, 51, 45), (158, 89, 66),
               "여울링 새 회원 모집", "줄넘기   ·   미트   ·   기초 체력", (), F_HDRM),
}
BOARDS = (
    ("boxing", -3.75, 6.15, 5.02, 6.23, .12, .032, .028),
    ("jump", -3.90, .50, 2.60, 3.38, .09, .022, 0.),
    ("food", 1.70, 6.20, 2.60, 3.38, .09, .026, .020),
)
ARCH_X, ARCH_R, ARCH_SPRING, ARCH_BOTTOM = -5.44, .63, 7.89, 7.58


def arch_profile(segments):
    return [(ARCH_X - ARCH_R * cos(i * pi / segments), ARCH_SPRING + ARCH_R * sin(i * pi / segments))
            for i in range(segments + 1)]


def stair_arch(mb, lo, hi, y):
    """상단 타일 벽의 개구부와 안쪽 반원 청회 채광창."""
    cx, r, spring, bottom, top = ARCH_X, ARCH_R, ARCH_SPRING, ARCH_BOTTOM, 8.73
    arc = arch_profile(12)
    opening = [(cx - r, bottom), (cx + r, bottom), *reversed(arc)]
    for x0, x1 in ((lo, cx - r), (cx + r, hi)):
        mb.rect(K.face_pts("y", y, -1, x0, x1, bottom, top), "ceramic")
    for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
        uv = mb.atlas.uv_tile("ceramic", x1 - x0, top - (z0 + z1) / 2)
        mb.quad([(x0, y, z0), (x1, y, z1), (x1, y, top), (x0, y, top)], uv, "ceramic")
    inset = y + .145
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
        mb.box(j, r, 0., d, 0., 7.8, "plaster", skip=("bottom", "front"))
        mb.box(l, j, y, td, 0., 9.2, "ceramic", skip=("bottom",))
        for z0, z1, material in ((0., 2.66, "ceramic"), (2.66, 5.65, "wood"), (5.65, 7.8, "ceramic")):
            mb.rect(K.face_pts("y", 0., -1, j, r, z0, z1), material)
        for name, lo, hi, z0, z1, *_ in BOARDS:
            board(mb, slots, name, lo, hi, z0, z1, offset=0.)
        arc = arch_profile(6)
        uv = mb.atlas.uv("window_backing")
        mb.rect(K.face_pts("y", y - .002, -1, ARCH_X - ARCH_R, ARCH_X + ARCH_R, ARCH_BOTTOM, ARCH_SPRING),
                "window_backing")
        for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
            mb.tri([(ARCH_X, y - .002, ARCH_SPRING), (x1, y - .002, z1), (x0, y - .002, z0)],
                   uv[:3], "window_backing")
        return mb, wins

    front(mb, wins, stage, j, r, 0., 2.52, "ceramic", (
        window(-3.18, 1.07, .20, 2.25, 0, "door_glass"),
        window(-1.82, 1.06, 1.10, 2.24, 0),
        window(2.75, 1.37, .88, 2.24, 0), window(4.39, 1.09, .235, 2.25, 0, "door_glass"),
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

    for name, lo, hi, z0, z1, depth, edge, channel in BOARDS:
        revised_board(mb, slots, name, lo, hi, z0, z1, depth=depth, stage=stage, edge=edge, channel=channel)
    revised_board(mb, slots, "vertical", -6.62, -6.14, 4.89, 6.26, wall=y, offset=.22, depth=.11,
                  stage=stage, edge=.023, blade=True)
    revised_board(mb, slots, "entry", -6.57, -6.19, 3.82, 4.60, wall=y, offset=.15, depth=.09,
                  stage=stage, edge=.019, blade=True)
    for lo, hi, wall in ((-6.07, -4.81, y), (-3.81, -2.56, 0.)):
        threshold(mb, lo, hi, wall)
    mb.box(2.04, 3.75, -.075, 0., 0., .23, "concrete_light", skip=("back", "bottom"))
    mb.box(5.02, 6.61, -.075, 0., 0., .23, "concrete_light", skip=("back", "bottom"))
    mb.box(3.75, 5.02, -.46, -.25, 0., .115, "concrete_light", skip=("bottom",))
    mb.box(3.75, 5.02, -.25, 0., 0., .23, "concrete_light", skip=("back", "bottom"))
    ac_bank(mb, d, 5.0, (3.57,), .70, stage)
    if stage == 0:
        lights(mb, [-3.3, -1.5, .3, 2.1, 3.9, 5.7], 6.36)
        board(mb, slots, "boxing_wrap", -2.32, -1.32, .32, .84, offset=.003, depth=.004)
        board(mb, slots, "banner", -.60, 1.80, 1.35, 2.05, offset=.055, depth=.006)
        for z in (1.325, 2.05):
            K.axbox(mb, "y", 0., -1, -.625, 1.825, .042, .074, z, z + .025, "iron_dark")
        for x in (-.625, 1.80):
            K.axbox(mb, "y", 0., -1, x, x + .025, .042, .074, 1.35, 2.05, "iron_dark")
        K.axbox(mb, "y", y, -1, -4.83, -4.30, .018, .15, .95, 1.57, "meter")
        DC.add_oct_tube(mb, (-4.44, y - .09, .25), (-4.44, y - .09, .95), .024, "pipe_white", n=6)
        downspout(mb, r - .36, d, 7.53)
        security_bars(mb, d, j + 2.05, 1.04, 1.91)
        vent(mb, "y", td, 1, -5.44, 7.86, .85, .40)
        K.paint(mb, "y", td, 1, -5.88, -5.34, 7.16, 7.47, "repair")
        wall_weather(mb, -1, y, -5.56, 3.00, .43, "weather_sill")
        wall_weather(mb, 1, d, 6.23, 3.92, .66, "weather_spout")
        gas_meters(mb, r, (10.56,), 1.05, 1.05, toward_back=True)
        vent(mb, "x", r, 1, 7.40, 2.42, .35, .30)
        roof_drain(mb, r - .39, d - .44, 6.71)
        mb.box(j + .08, j + 1.98, 1.10, 3.20, 8.42, 8.49, "spandrel")
        for x in (j + 1.73, j + .27):
            mb.box(x, x + .05, 3.02, 3.08, 6.71, 8.42, "iron_dark", skip=("bottom",))
    return mb, wins


if __name__ == "__main__":
    export_revision(NAME, build, SIGNS)
