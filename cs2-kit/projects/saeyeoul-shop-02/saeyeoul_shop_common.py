"""새여울 생활상가의 재질, 점포 조립 및 내보내기."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "korean-neighborhood-shop"))
from shop_core import DC, K, KX, F_HEAD, F_GOTH, F_HDRM, F_NUM, _dim, prism_x, sign_board


def _graphics(signs):
    """2048 아틀라스 안의 1024 칸에 독립 간판 이미지를 배치한다."""
    slots = {}
    y = [8, 8]
    for name, (aspect, *_design) in signs.items():
        column = min(range(2), key=y.__getitem__)
        w = min(496, round(410 * aspect))
        h = round(w / aspect)
        slots[name] = 8 + 512 * column, y[column], w, h
        y[column] += h + 16
    assert max(y) <= 1024

    def painter(ctx):
        import numpy as np
        from PIL import Image, ImageDraw, ImageFont

        sheet = Image.new("RGB", (1024, 1024), (76, 75, 71))
        for name, (_aspect, bg, fg, title, sub, mark, face) in signs.items():
            x, y0, w, h = slots[name]
            im = Image.new("RGB", (w + 8, h + 8), bg)
            draw = ImageDraw.Draw(im)
            if name == "boxing_wrap":
                draw.polygon([(0, h * .59), (w * .38, h * .73), (w * .24, h + 8), (0, h + 8)],
                             fill=(151, 56, 45))
                draw.polygon([(w * .79, 0), (w + 8, 0), (w + 8, h * .42)], fill=(149, 56, 45))
            draw.rectangle((6, 6, w + 1, h + 1), outline=tuple((a * 4 + b) // 5 for a, b in zip(bg, fg)))

            def line(string, cx, cy, size, width, font):
                ft = ImageFont.truetype(font, max(8, int(size)))
                if ft.getlength(string) > width:
                    ft = ImageFont.truetype(font, max(8, int(size * width / ft.getlength(string))))
                draw.text((cx, cy), string, fill=fg, font=ft, anchor="mm")

            if h > w:
                for i, char in enumerate(title):
                    line(char, w / 2 + 4, (i + 0.5) * h / len(title) + 4,
                         min(w * .70, h / len(title) * .77), w * .80, face)
            else:
                start = 12 + (h * .74 if mark else 0)
                if mark:
                    cx, cy, r = start / 2, h / 2 + 4, min(h * .235, start * .34)
                    draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=fg, width=max(1, int(r / 9)))
                    line(mark, cx, cy, r * 1.05, r * 1.45, F_NUM if mark.isascii() else F_GOTH)
                width = w - start - 11
                cx = start + width / 2 + 4
                line(title, cx, h * (.38 if sub else .49) + 4, h * .47, width, face)
                if sub:
                    line(sub, cx, h * .77 + 4, h * .20, width, F_HDRM)
            sheet.paste(im, (x - 4, y0 - 4))
        ctx.rgb[...] = np.asarray(sheet.resize((ctx.w, ctx.h), Image.Resampling.LANCZOS))

    return slots, painter


def atlas(seed, tile_color, signs):
    a = K.Atlas(size=2048, pad=16)
    slots, paint = _graphics(signs)
    a.add("sign_print", px=1024, gloss=.24, emissive=None, painter=paint)

    def ceramic(ctx):
        ctx.joints(cols=8, rows=4, width_m=.008, depth=.36, darken=.26, tone=5, seed=seed)
        ctx.grain(amp=2.5, scale_px=2, height=.04, seed=seed + 1)

    a.add("ceramic", color=tile_color, px=384, tile=(1.28, 1.20), gloss=.30, painter=ceramic)
    a.add("cream", color=(188, 175, 151), px=128, tile=(1.28, 1.20), gloss=.25, painter=ceramic)
    a.add("wood", color=(100, 77, 61), px=256, tile=(1.1, 1.65), gloss=.22,
          painter=DC._make_wood_soffit_painter(seed))
    a.add("plaster", color=(166, 161, 149), px=192, tile=(2.4, 2.4),
          painter=DC._make_plaster_painter(seed))
    a.add("concrete_light", color=(143, 141, 135), px=192, tile=(1.6, 1.6), gloss=.20,
          painter=DC._make_concrete_plinth_painter(seed))
    a.add("roof_deck", color=(105, 122, 111), px=192, tile=(2.4, 2.4), gloss=.18,
          painter=DC._make_terrace_floor_painter(seed))
    a.add("window", color=(68, 85, 94), px=256, gloss=.68, emissive=(255, 226, 184),
          painter=_dim(DC._make_window_painter(seed), .45))
    a.add("louver", color=(151, 154, 151), px=96, painter=DC._make_louver_painter(seed))
    a.add("meter", color=(160, 154, 131), px=96, painter=DC._make_meter_painter(seed))
    for name, color in {
        "window_backing": (64, 82, 93), "sash": (122, 126, 121), "sash_dark": (58, 64, 66),
        "blue_frame": (74, 99, 124), "stainless": (169, 172, 170), "iron_dark": (56, 58, 57),
        "door_wood": (94, 83, 71), "door_metal": (83, 90, 88), "equip_gray": (178, 178, 168),
        "pipe_white": (167, 167, 159), "sign_frame": (73, 71, 67),
        "awning_navy": (70, 94, 121), "awning_plum": (127, 87, 100), "awning_red": (154, 89, 79),
        "spandrel": (103, 111, 109), "lamp": (212, 209, 196),
    }.items():
        a.add(name, color=color, px=64, gloss=.24, emissive=None, painter=DC._solid(1.8, .19, .30, seed))
    return a, slots


def board(mb, slots, name, x0, x1, z0, z1, *, wall=0., offset=.012, depth=.075):
    x, y, w, h = slots[name]
    uv = KX.uv_cell(mb.atlas, "sign_print", x / 1024, 1 - (y + h) / 1024,
                    (x + w) / 1024, 1 - y / 1024)
    sign_board(mb, "y", wall, -1, x0, x1, z0, z1, depth, uv, region="sign_print", o0=offset)


def window(x, width, z0, z1, floor, kind="window", panes=1):
    return x - width / 2, x + width / 2, z0, z1, kind, floor, panes


def front(mb, wins, stage, x0, x1, z0, z1, region, openings=(), *, y=0., sash="sash", seed=1):
    DC.add_recessed_wall(mb, wins, "y", y, -1, x0, x1, z0, z1, region,
                         openings, stage, seed, sash_reg=sash)


def sides(mb, wins, stage, x0, x1, d, roof, floors, *, left_start=.22):
    for i, (axis, c, side, lo, hi) in enumerate((
        ("x", x0, -1, left_start, d - .22), ("x", x1, 1, .22, d - .22), ("y", d, 1, x0, x1),
    )):
        holes = [window(p, 1.12, z + .90, z + 2.00, f)
                 for f, z in enumerate(floors) for p in (lo + 2.05, hi - 1.65)]
        DC.add_recessed_wall(mb, wins, axis, c, side, lo, hi, 0., roof,
                             "plaster", holes, stage, 20 + i)


def roof(mb, x0, x1, y0, y1, z, top):
    """낮은 무광 연속 갓돌과 안쪽 방수 슬래브."""
    t = .24
    mb.box(x0 + t, x1 - t, y0 + t, y1 - t, z - .16, z, "roof_deck")
    for xa, xb, ya, yb in (
        (x0, x1, y0, y0 + t), (x0, x1, y1 - t, y1),
        (x0, x0 + t, y0 + t, y1 - t), (x1 - t, x1, y0 + t, y1 - t),
    ):
        mb.box(xa, xb, ya, yb, z, top - .075, "ceramic")
    for xa, xb, ya, yb in (
        (x0 - .043, x1 + .043, y0 - .043, y0 + t + .02),
        (x0 - .043, x1 + .043, y1 - t - .02, y1 + .043),
        (x0 - .043, x0 + t + .02, y0 + t + .02, y1 - t - .02),
        (x1 - t - .02, x1 + .043, y0 + t + .02, y1 - t - .02),
    ):
        mb.box(xa, xb, ya, yb, top - .075, top, "spandrel")


def threshold(mb, lo, hi, y=0.):
    mb.box(lo, hi, y - .48, y - .25, 0., .10, "concrete_light", skip=("bottom",))
    mb.box(lo, hi, y - .25, y - .004, 0., .196, "concrete_light", skip=("bottom",))


def interior(mb, x0, x1, y0, y1, z):
    # 비스듬히 보아도 반대편 창을 통해 건물이 비치지 않게 한다.
    mb.box(x0, x1, y0, y1, 0., z, "spandrel", skip=("bottom",))


def lights(mb, centers, z, y=0.):
    for x in centers:
        mb.box(x - .075, x + .075, y - .055, y, z - .07, z + .09, "equip_gray")
        DC.add_oct_tube(mb, (x, y - .05, z + .035), (x, y - .48, z + .105),
                        .019, "pipe_white", n=6)
        mb.box(x - .10, x + .10, y - .55, y - .43, z + .048, z + .132, "equip_gray")
        mb.box(x - .081, x + .081, y - .541, y - .44, z + .034, z + .048, "lamp")


def awning(mb, lo, hi, projection, z, region, stage):
    tip = z - .25
    prism_x(mb, [(0., z), (-projection, tip), (-projection, tip - .105),
                 (-projection + .045, tip - .105), (0., z - .045)], lo, hi, region, stage)


def export(name, build, tile_color, signs):
    a, slots = atlas(int(name[-2:]), tile_color, signs)
    main, wins = build(a, slots, 0)
    lod1, _ = build(a, slots, 1)
    lod2, _ = build(a, slots, 2)
    assert lod2.tri_count + 2 * len(wins.items) <= 500
    K.export_asset(name, 1, dict(main=main, lod1=lod1, lod2=lod2, windows=wins), a,
                   K.out_dir_from_argv("output"), lod2_tex=512, lot=(2, 2), front_yard=2.0)
