"""새여울 생활상가의 재질, 점포 조립 및 내보내기."""
from hashlib import sha256
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "korean-neighborhood-shop"))
from shop_core import DC, K, KX, F_HEAD, F_GOTH, F_HDRM, _dim, prism_x, sign_board


DEFAULT_CHANNELS = ("boxing", "food", "hair", "realty")


def _draw_graphics(signs, channel_names):
    """가로판은 최대 752px를 확보하고 세로판과 16px 이상 띄운다."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont

    slots, masks = {}, {}
    sheet = Image.new("RGB", (1024, 1024), (76, 75, 71))
    next_y = [16, 16]
    for name, (aspect, bg, fg, accent, title, sub, icon, face) in signs.items():
        vertical = aspect < 1
        col = int(vertical)
        w = min(116, round(275 * aspect)) if vertical else min(752, round(200 * aspect))
        h = round(w / aspect)
        x, y = (16, 800)[col], next_y[col]
        slots[name] = x, y, w, h
        next_y[col] += h + 16
        assert next_y[col] <= 1024, name

        im = Image.new("RGB", (2 * w, 2 * h), bg)
        title_mask = Image.new("L", im.size)
        draw = ImageDraw.Draw(im)
        W, H = im.size

        def line(string, cx, top, size, width, font, *, headline=False):
            ft = ImageFont.truetype(font, max(8, round(size)))
            if ft.getlength(string) > width:
                ft = ImageFont.truetype(font, max(8, int(size * width / ft.getlength(string))))
            left, baseline, right, _ = ft.getbbox(string)
            pos = (round(cx - (left + right) / 2), round(top - baseline))
            draw.text(pos, string, fill=fg, font=ft)
            if headline:
                ImageDraw.Draw(title_mask).text(pos, string, fill=255, font=ft)

        if vertical:
            draw.rectangle((W * .13, H * .065, W * .87, H * .105), fill=accent)
            step = H * .73 / len(title)
            for i, char in enumerate(title):
                size = min(W * .69, step * .79)
                line(char, W / 2, H * .16 + i * step, size, W * .78, face)
            draw.rectangle((W * .32, H * .91, W * .68, H * .938), fill=accent)
        else:
            draw.rectangle((W * .024, H * .86, W * .976, H * .91), fill=accent)
            left = W * .045
            if icon:
                side = H * .60
                draw.rounded_rectangle((left, H * .12, left + side, H * .72),
                                       radius=round(side * .11), fill=accent)
                for stroke in icon:
                    pts = [(left + u * side, H * .12 + v * side) for u, v in stroke]
                    draw.line(pts, fill=bg, width=max(2, round(side * .07)), joint="curve")
                left += side + H * .20
            available = W * .955 - left
            cx = left + available / 2
            line(title, cx, H * (.13 if sub else .23), H * .53, available, face, headline=True)
            if sub:
                line(sub, cx, H * .64, H * .20, available, F_GOTH)
        if name in channel_names:
            # The print stays sharp at full resolution. Only the extrusion uses a coarser silhouette.
            low_h = 68
            mask = title_mask.resize((round(low_h * aspect), low_h), Image.Resampling.BOX)
            masks[name] = np.asarray(mask) >= 128
            assert masks[name].any(), name
        sheet.paste(im.resize((w, h), Image.Resampling.LANCZOS), (x, y))
    return slots, masks, np.asarray(sheet)


def _graphics(signs, cache, channel_names):
    import numpy as np

    # The kit builds with system Python first. Bundled Blender may lack Pillow.
    key = sha256(Path(__file__).read_bytes() + repr((signs, channel_names)).encode()).hexdigest()
    try:
        slots, masks, rgb = _draw_graphics(signs, channel_names)
    except ImportError:
        with np.load(cache) as saved:
            if saved["key"].item() != key:
                raise RuntimeError("Run the kit OBJ pass to regenerate sign graphics.")
            slots = dict(zip(signs, saved["slots"].tolist()))
            masks = {name: saved["mask_" + name] for name in signs if "mask_" + name in saved}
            rgb = saved["rgb"]
    else:
        cache.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=cache.parent, suffix=".npz", delete=False) as tmp:
            np.savez(tmp, key=key, slots=list(slots.values()), rgb=rgb,
                     **{"mask_" + name: mask for name, mask in masks.items()})
        Path(tmp.name).replace(cache)

    def painter(ctx):
        ctx.rgb[...] = rgb

    return slots, masks, painter


def atlas(seed, tile_color, signs, cache, *, channel_names=DEFAULT_CHANNELS,
          window_emissive=(255, 226, 184)):
    a = K.Atlas(size=2048, pad=16)
    slots, masks, paint = _graphics(signs, cache, channel_names)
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
    a.add("window", color=(68, 85, 94), px=256, gloss=.68, emissive=window_emissive,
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
    for name in masks:
        a.add("letter_" + name, color=signs[name][2], px=32, gloss=.27, emissive=None)
    return a, (slots, masks)


def _runs(values):
    import numpy as np

    changes = np.flatnonzero(np.diff(values, prepend=False, append=False))
    return zip(changes[::2], changes[1::2])


def _channels(mb, mask, region, x0, x1, z0, z1, panel, projection):
    """Extrude only the title pixels, keeping side faces on silhouette edges."""
    import numpy as np

    h, w = mask.shape
    xs, zs = np.linspace(x0, x1, w + 1), np.linspace(z1, z0, h + 1)
    tip = panel - projection
    active = {}
    for row in range(h + 1):
        spans = set(_runs(mask[row])) if row < h else set()
        for i, j in sorted(active.keys() - spans):
            mb.rect(K.face_pts("y", tip, -1, xs[i], xs[j], zs[row], zs[active.pop((i, j))]), region)
        for span in sorted(spans - active.keys()):
            active[span] = row

    def edge(a, b):
        mb.rect([(a[0], panel, a[1]), (b[0], panel, b[1]),
                 (b[0], tip, b[1]), (a[0], tip, a[1])], "sign_frame")

    for row, changes in enumerate(np.diff(mask.astype("int8"), axis=0, prepend=0, append=0)):
        for direction in (1, -1):
            for i, j in _runs(changes == direction):
                a, b = (j, i) if direction == 1 else (i, j)
                edge((xs[a], zs[row]), (xs[b], zs[row]))
    for col, changes in enumerate(np.diff(mask.astype("int8"), axis=1, prepend=0, append=0).T):
        for direction in (1, -1):
            for i, j in _runs(changes == direction):
                a, b = (i, j) if direction == 1 else (j, i)
                edge((xs[col], zs[a]), (xs[col], zs[b]))


def board(mb, graphics, name, x0, x1, z0, z1, *, wall=0., offset=.012, depth=.075,
          stage=2, edge=0., blade=False):
    slots, masks = graphics
    x, y, w, h = slots[name]
    uv = KX.uv_cell(mb.atlas, "sign_print", x / 1024, 1 - (y + h) / 1024,
                    (x + w) / 1024, 1 - y / 1024)
    sign_board(mb, "y", wall, -1, x0, x1, z0, z1, depth, uv, region="sign_print", o0=offset)
    if stage == 2:
        return
    front_o = offset + depth
    if edge:
        for lo, hi in ((z0, z0 + edge), (z1 - edge, z1)):
            K.axbox(mb, "y", wall, -1, x0, x1, front_o, front_o + .018, lo, hi,
                    "sign_frame", skip=("back",))
        for lo, hi in ((x0, x0 + edge), (x1 - edge, x1)):
            K.axbox(mb, "y", wall, -1, lo, hi, front_o, front_o + .018,
                    z0 + edge, z1 - edge, "sign_frame", skip=("back", "top", "bottom"))
    if stage == 0 and blade:
        for x, side in ((x0, -1), (x1, 1)):
            mb.quad(K.face_pts("x", x + side * .002, side, wall - front_o + .012,
                               wall - offset - .012, z0 + .028, z1 - .028), uv, "sign_print")
    if stage == 0 and name in masks:
        _channels(mb, masks[name], "letter_" + name, x0, x1, z0, z1, wall - front_o, .039)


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
    out = Path(K.out_dir_from_argv("output"))
    cache = out.parent / "work" / f"{name}_sign_graphics.npz"
    a, graphics = atlas(int(name[-2:]), tile_color, signs, cache)
    main, wins = build(a, graphics, 0)
    lod1, _ = build(a, graphics, 1)
    lod2, _ = build(a, graphics, 2)
    assert lod2.tri_count + 2 * len(wins.items) <= 500
    K.export_asset(name, 1, dict(main=main, lod1=lod1, lod2=lod2, windows=wins), a,
                   str(out), lod2_tex=512, lot=(2, 2), front_yard=2.0)
