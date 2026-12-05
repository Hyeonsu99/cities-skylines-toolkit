"""새여울 먹자·PC방 코너 근린상가."""
from pathlib import Path
import os
import sys
from types import SimpleNamespace
import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parent),
               str(Path(__file__).resolve().parents[1] / "saeyeoul-shop-02")]
from saeyeoul_shop_common import (
    DC, F_GOTH, F_HDRM, F_HEAD, K, KX, _channels, atlas, awning, board, interior, lights,
    roof, threshold, window,
)
from surface_weather_04 import surface_weather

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
               ), F_GOTH),
    "wrap": (9.6, (79, 103, 119), (208, 220, 216), (118, 154, 163),
             "모퉁픽   /   TEAM PLAY", "", CONTROLLER, F_HDRM),
    "directory": (6., (67, 76, 73), (220, 214, 179), (139, 153, 120),
                  "2 · 3 · 4층 입구", "", (), F_GOTH),
    "blade_pc": (.28, (54, 62, 77), (200, 221, 225), (100, 157, 173), "2FPC", "", (), F_GOTH),
    "blade_studio": (.32, (172, 157, 187), (64, 47, 76), (111, 76, 139), "3층운동", "", (), F_HDRM),
    "blade_grill": (.30, (215, 171, 81), (112, 57, 54), (170, 93, 57), "닭갈비", "", (), F_HEAD),
    "menu": (1.05, (65, 62, 54), (217, 207, 178), (179, 131, 74), "닭갈비", "철판 · 볶음밥", (), F_HEAD),
}


def street_sign(mb, graphics, name, lo, hi, bottom, top, stage, *, side=False,
                channel=0., offset=.012, depth=.075, **kwargs):
    # 정면 간판 모듈을 우측 도로면으로 90도 돌려 UV와 글자 돌출 방향을 함께 유지한다.
    first = len(mb.verts)
    slots, masks = graphics
    board(mb, (slots, {}), name, lo, hi, bottom, top, stage=stage,
          offset=offset, depth=depth, **kwargs)
    if stage == 0 and channel:
        _channels(mb, masks[name], "letter_" + name, lo, hi, bottom, top,
                  -offset - depth, channel)
    if stage == 0 and kwargs.get("edge"):
        for fastener in (lo + .18, hi - .18):
            for z in (bottom + .035, top - .035):
                KX.ax_bevel(mb, "y", 0., -1, fastener - .022, fastener + .022,
                            offset + depth + .019, offset + depth + .031,
                            z - .012, z + .012, "fastener", bevel=.003)
    if side:
        mb.verts[first:] = [(RIGHT - y, x, z) for x, y, z in mb.verts[first:]]


def signs(mb, graphics, stage):
    put = (
        ("grill", .77, 9.12, 2.58, 3.70, .120, .030, False, .032),
        ("grill", .08, 7.28, 2.58, 3.70, .120, .030, True, .032),
        ("snack", -6.40, -.80, 2.68, 3.48, .105, .024, False, 0.),
        ("pc", .82, 8.62, 5.62, 6.44, .100, .024, False, .025),
        ("pc", .55, 7.15, 5.62, 6.40, .100, .024, True, 0.),
        ("studio", -5.90, .90, 8.70, 9.45, .090, .026, False, 0.),
    )
    for name, lo, hi, z0, z1, depth, edge, side, channel in put:
        if stage < 2 or name in ("grill", "pc"):
            street_sign(mb, graphics, name, lo, hi, z0, z1, stage,
                        side=side, depth=depth, edge=edge, channel=channel)
    mb.box(9.12, 9.28, -.080, .08, 2.58, 3.70, "sign_frame")
    if stage == 2:
        return
    for name, z0, z1 in (
        ("blade_grill", 4.05, 5.65),
        ("blade_pc", 6.88, 8.48),
        ("blade_studio", 9.90, 11.45),
    ):
        x0, x1, y = 9.27, 9.76, .21
        board(mb, (graphics[0], {}), name, x0, x1, z0, z1, wall=y,
              depth=.12, edge=.021, offset=.012, stage=stage)
        u, v, w, h = graphics[0][name]
        uv = KX.uv_cell(mb.atlas, "sign_print", u / 1024, 1 - (v + h) / 1024,
                        (u + w) / 1024, 1 - v / 1024)
        mb.quad(K.face_pts("y", y - .010, 1, x0 + .021, x1 - .021,
                           z0 + .021, z1 - .021), uv, "sign_print")
        for z in (z0 + .12, z1 - .18):
            mb.box(RIGHT + .003, x0, y - .09, y - .025, z, z + .05, "iron_dark")
    street_sign(mb, graphics, "directory", -8.82, -7.02, 2.52, 2.77, stage, depth=.027)
    for lo, hi, z1, side in ((.76, 7.26, 4.43, False), (.55, 6.55, 4.41, True)):
        street_sign(mb, graphics, "wrap", lo, hi, 4.01, z1, stage, side=side, depth=.006)
    if stage == 0 and os.getenv("SAEYEOUL04_MENU", "1") != "0":
        menu_board(mb, graphics)


def menu_board(mb, graphics):
    # 0.48 x 0.96 m sandwich board on the side-road setback, clear of the door and AC bank.
    x, y = 9.68, 7.15
    for normal in (-1, 1):
        first = len(mb.verts)
        board(mb, (graphics[0], {}), "menu", -.24, .24, .09, .96,
              depth=.023, offset=.018, edge=.020, stage=0)
        for a in (-.23, .23):
            mb.box(a - .01, a + .01, -.038, -.018, 0., .09, "sign_frame", skip=("bottom",))
        mb.verts[first:] = [(x + normal * (.17 - u) * (1 - .86 * z / .96),
                             y + normal * a, z) for a, u, z in mb.verts[first:]]
    mb.box(x - .03, x + .03, y - .21, y + .21, .936, .971, "sign_frame",
           skip=("bottom",))


def rooftop(mb, stage):
    z = EAVES
    mb.box(-7.66, -4.86, 7.25, 10.35, z, z + 1.65, "plaster", skip=("bottom",))
    mb.box(-7.70, -4.82, 7.21, 10.39, z + 1.65, z + 1.73, "spandrel")
    mb.box(-6.77, -5.87, 7.225, 7.248, z + .08, z + 1.53, "service_door")
    mb.box(.16, 1.44, 8.83, 9.93, z, z + .13, "concrete_light", skip=("bottom",))
    mb.box(.20, 1.40, 8.88, 9.88, z + .13, z + 1.23, "tank", skip=("bottom",))
    mb.box(5.07, 5.72, 10.91, 11.41, z, z + .60, "duct", skip=("bottom",))
    x, y = -3.17, 9.55
    mb.box(x - .21, x + .21, y - .21, y + .21, z, z + .16,
           "antenna_base", skip=("bottom",))
    DC.add_oct_tube(mb, (x, y, z + .16), (x, y, z + 2.06), .045, "duct", n=8)
    for cx in (x - .17, x + .17):
        mb.box(cx - .11, cx + .11, y + .18, y + .28, z + 1.21, z + 2.06, "antenna_panel")
    for zz in (z + 1.37, z + 1.88):
        mb.box(x - .24, x + .24, y - .03, y + .18, zz, zz + .038, "duct")
    if stage == 0:
        for cx in (x - .17, x + .17):
            drop = x + (cx - x) * .12
            route = [(cx, y + .19, z + 1.22), (cx, y + .19, z + 1.10),
                     (cx * .5 + x * .5, y + .11, z + 1.06), (drop, y + .07, z + 1.18),
                     (drop, y + .055, z + .17)]
            for start, end in zip(route, route[1:]):
                DC.add_oct_tube(mb, start, end, .015, "cable", n=6)
        for px in (-7.90, 7.65):
            DC.add_oct_tube(mb, (px, 10.96, z), (px, 10.96, z + .015), .075, "iron_dark", n=12)
            for q in (-.048, -.024, .0, .024, .048):
                mb.box(px + q - .004, px + q + .004, 10.917, 11.003, z + .015, z + .024, "fastener",
                       skip=("bottom",))
        for px in (.50, .80, 1.10):
            mb.box(px - .014, px + .014, 9.88, 9.901, z + .17, z + 1.19, "tank",
                   skip=("front",))
        DC.add_oct_tube(mb, (.8, 9.38, z + 1.23), (.8, 9.38, z + 1.29), .14, "tank", n=12)
        for start, end in (((1.40, 9.22, z + .33), (1.57, 9.22, z + .33)),
                           ((1.57, 9.22, z + .33), (1.57, 9.22, z + .04))):
            DC.add_oct_tube(mb, start, end, .029, "duct", n=8)


def rear_services(mb, stage):
    d = DEPTH
    K.axbox(mb, "y", d, 1, 5.25, 5.63, .12, .44, 2.29, 13.38, "duct")
    K.axbox(mb, "y", d, 1, 5.25, 5.63, 0., .12, 2.29, 2.61, "duct", skip=("back",))
    # Bridge across the coping without cutting through it.
    mb.box(5.25, 5.63, 12.22, 12.54, 13.38, 13.71, "duct", skip=("bottom", "top"))
    mb.box(5.25, 5.63, 11.16, 12.54, 13.71, 14.03, "duct")
    mb.box(5.25, 5.63, 11.16, 11.46, 13.50, 13.71, "duct", skip=("bottom", "top"))
    # Wall flashing with a turned-down drip lip below the duct crossing.
    mb.box(5.16, 5.72, 12.104, 12.22, 12.86, 12.90, "duct")
    mb.box(5.162, 5.718, 12.188, 12.218, 12.823, 12.86, "duct", skip=("top",))
    if stage != 0:
        return
    for zz in (3.05, 4.85, 6.65, 8.45, 10.25, 12.05):
        K.axbox(mb, "y", d, 1, 5.30, 5.58, .002, .12, zz, zz + .055,
                "duct", skip=("back",))
    for zz in (4.91, 8.01):
        K.axbox(mb, "x", LEFT, -1, 8.15, 8.65, .004, .042, zz, zz + .35, "louver")
    for pos in (9.85, 10.23):
        K.axbox(mb, "x", LEFT, -1, pos - .135, pos + .135, .005, .155, .91, 1.23, "meter")
        DC.add_oct_tube(mb, (LEFT - .07, pos, .78), (LEFT - .07, pos, .91), .020, "gas_pipe")
    DC.add_oct_tube(mb, (LEFT - .07, 9.60, .78), (LEFT - .07, 10.52, .78), .020, "gas_pipe")
    for pos in np.linspace(5.04, 5.76, 6):
        K.axbox(mb, "x", LEFT, -1, pos - .013, pos + .013, .014, .044,
                1.05, 1.80, "iron_dark")
    for pos in (4.98, 5.82):
        K.axbox(mb, "x", LEFT, -1, pos - .015, pos + .015, .044, .071, 1.08, 1.77, "iron_dark")
    for zz in (1.05, 1.77):
        K.axbox(mb, "x", LEFT, -1, 4.95, 5.85, .044, .071, zz, zz + .03, "iron_dark")


def road_services(mb):
    for x in (1.12, 1.98, 2.84, 3.70, 4.56, 5.42, 6.28):
        KX.ax_bevel(mb, "y", 0., -1, x - .235, x + .235, .005, .08,
                    2.04, 2.47, "equip_gray", bevel=.009)
        DC.add_oct_tube(mb, (x, -.081, 2.255), (x, -.102, 2.255), .154, "iron_dark", n=12)
        for dz in (-.10, -.066, -.033, 0., .033, .066, .10):
            half = (.143 ** 2 - dz ** 2) ** .5
            K.axbox(mb, "y", 0., -1, x - half, x + half, .103, .122,
                    2.255 + dz - .007, 2.255 + dz + .007, "grille", skip=("back",))
        for dx in (-.193, .193):
            K.axbox(mb, "y", 0., -1, x + dx - .011, x + dx + .011, .081, .090,
                    2.09, 2.112, "fastener", skip=("back",))
    for pos, z in ((8.62, .31), (9.58, .31), (9.58, 1.13)):
        K.axbox(mb, "x", RIGHT, 1, pos - .41, pos + .41, .08, .40, z, z + .55, "equip_gray")
        K.axbox(mb, "x", RIGHT, 1, pos - .42, pos + .42, .075, .405, z + .55, z + .575,
                "equip_gray")
        K.paint(mb, "x", RIGHT + .40, 1, pos - .36, pos + .36, z + .05, z + .50, "grille")
        DC.add_oct_tube(mb, (RIGHT + .405, pos - .10, z + .27),
                        (RIGHT + .43, pos - .10, z + .27), .17, "grille", n=12)
        for a in (pos - .29, pos + .29):
            K.axbox(mb, "x", RIGHT, 1, a - .022, a + .022, .008, .415, z - .045, z, "iron_dark")
        # Each low-voltage/condensate branch joins the common cover near the wall.
        end = 9.86 if pos == 8.62 else 10.06
        K.axbox(mb, "x", RIGHT, 1, pos + .28, end, .004, .049,
                z + .19, z + .26, "pipe_white")
        DC.add_oct_tube(mb, (RIGHT + .061, pos + .28, z + .185),
                        (RIGHT + .061, pos + .28, z + .09), .012, "pipe_white", n=8)
        DC.add_oct_tube(mb, (RIGHT + .061, pos + .28, z + .09),
                        (RIGHT + .061, 9.86 if pos == 8.62 else 10.095, z + .09),
                        .012, "pipe_white", n=8)
    K.axbox(mb, "x", RIGHT, 1, 10.06, 10.13, .004, .049, .192, 1.68, "pipe_white")
    DC.add_oct_tube(mb, (RIGHT + .061, 10.095, 1.29),
                    (RIGHT + .061, 10.095, .18), .012, "pipe_white", n=8)
    # 50 mm wall clearance, 100 mm shaft, 1.80 m clamp pitch.
    y = 11.45
    for start, end in (((RIGHT + .10, y, .30), (RIGHT + .10, y, EAVES - .14)),
                       ((RIGHT + .10, y, .30), (RIGHT + .24, y, .13))):
        DC.add_oct_tube(mb, start, end, .05, "downspout", n=12)
    for z in np.arange(.68, 12.36, 1.80):
        DC.add_oct_tube(mb, (RIGHT + .10, y, z), (RIGHT + .10, y, z + .038), .060, "duct", n=12)
        K.axbox(mb, "x", RIGHT, 1, y - .020, y + .020, .003, .048, z, z + .038,
                "duct", skip=("left",))


def build(a, graphics, stage):
    mb, wins = K.MeshBuilder(a, split_tiles=stage == 0), K.WindowSet()
    l, r, d = LEFT, RIGHT, DEPTH
    if stage == 2:
        mb.box(l, r, 0., d, 0., FLOORS[1],
               {"front": "granite", "right": "granite", "default": "plaster"}, skip=("bottom", "top"))
        mb.box(l, r, 0., d, FLOORS[1], EAVES,
               {"front": "stone", "right": "stone", "default": "plaster"}, skip=("bottom", "top"))
        roof(mb, l, r, 0., d, EAVES, TOP)
        mb.box(-7.66, -4.86, 7.25, 10.35, EAVES, EAVES + 1.73, "plaster", skip=("bottom",))
        mb.box(.20, 1.40, 8.88, 9.88, EAVES, EAVES + 1.23, "tank", skip=("bottom",))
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
        ("y", d, 1, l, r,
         (window(-8.04, .98, .02, 2.13, 0, "door_solid", panes=3),
          window(5.44, .98, .02, 2.13, 0, "door_solid", panes=3)), (-1.85, 3.38, 7.01)),
        ("x", l, -1, .22, d - .22, (window(5.40, .90, 1.05, 1.80, 0),),
         (2.23, 6.51, 9.90)),
    )
    for i, (axis, c, side, lo, hi, ground, bays) in enumerate(faces):
        DC.add_recessed_wall(mb, wins, axis, c, side, lo, hi, 0., FLOORS[1],
                             "granite" if i < 2 else "plaster",
                             ground, stage, 40 + i, sash_reg="sash_dark")
        for floor, z in enumerate(FLOORS[1:], 1):
            sill = (1.03 if i < 2 else .90) if floor == 1 else .68
            head = 1.87 if floor == 1 else 1.92
            holes = [window(x, 1.31 if i < 2 else 1.10, z + sill, z + head, floor, panes=2)
                     for x in bays]
            if i == 2:
                holes.append(window(-8.04, .65, z + .90, z + 1.85, floor))
            DC.add_recessed_wall(mb, wins, axis, c, side, lo, hi, z, z + 3.1,
                                 "stone" if i < 2 else "plaster", holes, stage, 50 + i,
                                 sash_reg="sash_dark")
            K.axbox(mb, axis, c, side, lo, hi, 0., .056, z + .095, z + .20, "spandrel")
        if i < 2:
            edges = ([lo, -8.73, -7.10, -6.34, -5.02, 6.35, 7.83, hi] if i == 0
                     else [lo, .82, 2.28, hi])
            for a0, a1 in zip(edges[::2], edges[1::2]):
                K.axbox(mb, axis, c, side, a0, a1, .003, .055, .035, .185, "granite_base")
    interior(mb, l + .42, r - .42, .42, d - .42, EAVES - .19)
    roof(mb, l, r, 0., d, EAVES, TOP)
    rooftop(mb, stage)
    rear_services(mb, stage)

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
        road_services(mb)
    return mb, wins


def export():
    out = Path(K.out_dir_from_argv("output"))
    cache = out.parent / "work" / f"{NAME}_sign_graphics.npz"
    a, graphics = atlas(4, (149, 148, 144), SIGNS, cache,
                        channel_names=("grill", "pc"), window_emissive=None)
    # Match the raised lettering to the print at a finer resolution in close views.
    slots, masks = graphics
    sheet = SimpleNamespace(rgb=np.empty((1024, 1024, 3), dtype=np.uint8))
    a.cells["sign_print"]["painter"](sheet)
    # Scale the floor prefix in the title while keeping the icon and second line intact.
    x, y, w, h = slots["pc"]
    bg, fg = SIGNS["pc"][1:3]
    title = sheet.rgb[y + round(.12 * h):y + round(.63 * h), x + round(.17 * w):x + w]
    ink = np.abs(title.astype(int) - fg).max(axis=2) < 38
    cols = np.flatnonzero(np.diff(ink.any(axis=0), prepend=False, append=False))
    assert len(cols) >= 6
    lo, hi = cols[0], cols[3]
    _, rows = np.nonzero(ink[:, lo:hi].T)
    top, bottom = rows.min(), rows.max() + 1
    prefix = title[top:bottom, lo - 2:hi + 2].copy()
    title[:, lo - 2:hi + 2] = bg
    pw, ph = round(prefix.shape[1] * .70), round(prefix.shape[0] * .70)
    title[bottom - ph:bottom, hi + 2 - pw:hi + 2] = K._resize(prefix, pw, ph, smooth=True)

    def sign_print(ctx):
        ctx.rgb[...] = sheet.rgb

    a.cells["sign_print"].update(painter=sign_print)
    for name in masks:
        x, y, w, h = slots[name]
        rows = y + np.floor((np.arange(90) + .5) * h / 90).astype(int)
        width = round(90 * w / h)
        cols = x + np.floor((np.arange(width) + .5) * w / width).astype(int)
        print_rgb = sheet.rgb[rows[:, None], cols].astype(int)
        fg = np.array(SIGNS[name][2])
        masks[name] = (np.abs(print_rgb - fg).max(axis=2) < 30) & (np.arange(90)[:, None] < 57)

    def stone(ctx):
        joint = ctx.joints(cols=2, rows=2, width_m=.0045, depth=.24, darken=0., tone=6, seed=42)
        ctx.grain(amp=3.5, scale_px=2, height=.085, seed=43)
        ctx.rgb[joint > 0] = np.array((133, 132, 126)) + ctx.noise(2, 2., seed=44)[joint > 0, None]

    def ceramic(ctx):
        joint = ctx.joints(cols=8, rows=4, width_m=.004, depth=.24, darken=0., tone=3., seed=4)
        ctx.grain(amp=2.5, scale_px=2, height=.04, seed=5)
        ctx.rgb[joint > 0] = np.array((128, 127, 123)) + ctx.noise(2, 2., seed=6)[joint > 0, None]
        _, h = ctx.meters()
        ctx.rgb[...] -= (8 * np.clip((h - .55) / .115, 0, 1) * (h <= .665))[..., None]

    def plaster(ctx):
        DC._make_plaster_painter(4)(ctx)
        ctx.gloss[...] = np.clip(ctx.gloss, .18, .32)

    def granite(ctx):
        KX.stone_trim(4)(ctx)
        ctx.joints(cols=2, rows=2, width_m=.003, depth=.16, darken=.14, tone=2., seed=48)

    a.cells["ceramic"].update(painter=ceramic)
    a.cells["plaster"].update(color=(147, 148, 143), gloss=.25, painter=plaster)
    a.cells["roof_deck"].update(color=(115, 121, 124))
    a.cells["equip_gray"].update(color=(162, 164, 157))
    a.cells["pipe_white"].update(color=(169, 166, 154))
    a.cells["door_metal"].update(color=(88, 94, 90), gloss=.19, painter=None)
    a.add("stone", color=(154, 153, 146), px=256, tile=(2.3, 1.55), gloss=.25, painter=stone)
    a.add("granite", color=(100, 95, 92), px=192, tile=(1.28, 1.20), gloss=.27, painter=granite)
    for material, color in {
        "granite_base": (88, 83, 80), "service_door": (88, 94, 90),
        "tank": (165, 158, 139), "duct": (106, 112, 111), "antenna_panel": (167, 170, 169),
        "antenna_base": (132, 132, 125), "cable": (53, 56, 54), "gas_pipe": (164, 142, 95),
        "downspout": (121, 123, 119), "grille": (76, 79, 77), "fastener": (133, 135, 130),
    }.items():
        a.add(material, color=color, px=32, gloss=.24)
    bake_weather = surface_weather(K, a, 384, 128, (0, 0, 0))
    main, windows = build(a, graphics, 0)
    bake_weather(main, [
        (1, DEPTH, "plaster", [
            (-6.64, -6.04, 1.15, 1.61, "repair", 9),
            (2.17, 2.67, 8.62, 9.30, "repair", -7),
            (5.56, 5.76, 11.78, 12.82, "runoff", -12),
        ]),
        (0, LEFT, "plaster", [(10.53, 11.01, .32, .71, "repair", 8)]),
        (1, 0., "granite", [(x - .06, x + .06, 2.48, 2.77, "runoff", -10)
                            for x in (1.12, 3.70, 6.28)]),
        (2, EAVES, "roof_deck", [(x - .34, x + .34, 10.62, 11.30, "drain", -8)
                                 for x in (-7.90, 7.65)]),
    ])
    lod1, _ = build(a, graphics, 1)
    lod2, _ = build(a, graphics, 2)
    assert lod1.tri_count < main.tri_count / 2
    assert lod2.tri_count + len(windows.items) * 2 <= 500
    assert 22153 <= main.tri_count <= 24483
    K.export_asset(NAME, 1, dict(main=main, lod1=lod1, lod2=lod2, windows=windows), a,
                   str(out), lod2_tex=512, lot=(3, 2), front_yard=2.0)


if __name__ == "__main__":
    export()
