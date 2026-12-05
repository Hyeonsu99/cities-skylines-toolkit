"""Bake local color changes into the two 04 models' existing wall surfaces."""
import numpy as np


def mask(kind, u, v):
    if kind == "repair":
        bend = .025 * np.sin(23 * v)
        edge = np.maximum(abs(u - .5 + bend), abs(v - .50 + .02 * np.sin(18 * u)))
        return np.clip((.45 - edge) / .11, 0, 1)
    if kind == "drain":
        radius = np.hypot(u - .5, v - .5)
        return np.clip((.48 - radius) / .18, 0, 1)
    center = .5 + .08 * np.sin(v * 7)
    width = .39 * (.52 + .48 * v)
    return np.clip(1 - abs(u - center) / width, 0, 1) * np.clip(np.minimum(v * 2.2, (1 - v) * 15), 0, 1)


def surface_weather(kit, atlas, size, density, ctrl):
    """Register the swatch before meshing so its packed UVs stay stable."""
    rgb = np.full((size, size, 3), 141., dtype=np.float32)
    gloss = np.full((size, size), .23, dtype=np.float32)
    heights = np.zeros((size, size), dtype=np.float32)

    def painter(ctx):
        ctx.rgb[...] = rgb
        ctx.gloss[...] = gloss
        ctx.height[...] = heights

    region = atlas.add("weather_04", px=size, ctrl=ctrl, painter=painter)
    sources = {}
    cursor_x = cursor_y = shelf = 0
    measured = {}

    def pack(points, uv, tag, zones, a_axis, b_axis):
        nonlocal cursor_x, cursor_y, shelf
        a0, a1 = points[:, a_axis].min(), points[:, a_axis].max()
        b0, b1 = points[:, b_axis].min(), points[:, b_axis].max()
        w = max(4, round((a1 - a0) * density))
        h = max(4, round((b1 - b0) * density))
        guard = 4
        if cursor_x + w + guard * 2 > size:
            cursor_x, cursor_y, shelf = 0, cursor_y + shelf, 0
        if cursor_y + h + guard * 2 > size:
            raise ValueError("04 weather swatch overflow")
        x, y = cursor_x + guard, cursor_y + guard
        cursor_x += w + guard * 2
        shelf = max(shelf, h + guard * 2)
        c = atlas.cells[tag]
        if tag not in sources:
            cx, cy, cw, ch = c["rect"]
            source = kit._CellCtx(cw, ch, c)
            c["painter"](source)
            sources[tag] = source, cx, cy, cw, ch
        source, cx, cy, cw, ch = sources[tag]
        yy, xx = np.meshgrid(np.linspace(b1, b0, h), np.linspace(a0, a1, w), indexing="ij")
        direction = points[1] - points[0]
        height = points[3] - points[0]
        fa = (xx - points[0, a_axis]) / direction[a_axis]
        fb = (yy - points[0, b_axis]) / height[b_axis]
        samples = uv[0] + fa[..., None] * (uv[1] - uv[0]) + fb[..., None] * (uv[3] - uv[0])
        sx = np.clip(samples[..., 0] * atlas.size - cx - .5, 0, cw - 1)
        sy = np.clip((1 - samples[..., 1]) * atlas.size - cy - .5, 0, ch - 1)
        ix, iy = sx.astype(int), sy.astype(int)
        ix1, iy1 = np.minimum(ix + 1, cw - 1), np.minimum(iy + 1, ch - 1)

        def sample(field):
            tx, ty = sx - ix, sy - iy
            if field.ndim == 3:
                tx, ty = tx[..., None], ty[..., None]
            lo = field[iy, ix] * (1 - tx) + field[iy, ix1] * tx
            hi = field[iy1, ix] * (1 - tx) + field[iy1, ix1] * tx
            return lo * (1 - ty) + hi * ty

        value = sample(source.rgb)
        for aa, ab, ba, bb, kind, delta in zones:
            influence = mask(kind, (xx - aa) / (ab - aa), (yy - ba) / (bb - ba))
            change = delta * influence * ((xx >= aa) & (xx <= ab) & (yy >= ba) & (yy <= bb))
            value += change[..., None]
            key = (kind, delta)
            measured[key] = max(measured.get(key, 0.), float(np.abs(change).max()))
        sl = (slice(y - guard, y + h + guard), slice(x - guard, x + w + guard))
        rgb[sl] = np.pad(value, ((guard, guard), (guard, guard), (0, 0)), mode="edge")
        gloss[sl] = np.pad(sample(source.gloss), guard, mode="edge")
        heights[sl] = np.pad(sample(source.height), guard, mode="edge")
        u0, v0, _, v1 = atlas._uvrect(region)
        return [(u0 + (x + .5 + (u - a0) / (a1 - a0) * (w - 1)) / atlas.size,
                 v0 + (v1 - v0) - (y + .5 + (b1 - v) / (b1 - b0) * (h - 1)) / atlas.size)
                for u, v in points[:, (a_axis, b_axis)]]

    def apply(mesh, planes):
        # Cut only affected rectangles into the existing wall quads. There is no
        # second face, alpha blend, or depth offset above the original wall.
        for i, (face, tag) in enumerate(list(zip(mesh.faces, mesh.tags))):
            pts = np.array([mesh.verts[j] for j in face])
            if len(face) != 4:
                continue
            for axis, plane, material, zones in planes:
                if tag != material or not np.allclose(pts[:, axis], plane, atol=1e-6):
                    continue
                a_axis, b_axis = ((0, 1) if axis == 2 else (1 - axis, 2))
                da = pts[1, a_axis] - pts[0, a_axis]
                db = pts[3, b_axis] - pts[0, b_axis]
                if not da or not db or abs(pts[1, b_axis] - pts[0, b_axis]) > 1e-6:
                    continue
                uv = np.array(mesh.uvs[i])
                rects = [((0., 1., 0., 1.), [])]
                for aa, ab, ba, bb, kind, delta in zones:
                    ua, ub = sorted(((aa - pts[0, a_axis]) / da, (ab - pts[0, a_axis]) / da))
                    va, vb = sorted(((ba - pts[0, b_axis]) / db, (bb - pts[0, b_axis]) / db))
                    updated = []
                    for (x0, x1, y0, y1), active in rects:
                        xa, xb, ya, yb = max(x0, ua), min(x1, ub), max(y0, va), min(y1, vb)
                        if xb - xa < 1e-5 or yb - ya < 1e-5:
                            updated.append(((x0, x1, y0, y1), active))
                            continue
                        for p in ((x0, xa, y0, y1), (xb, x1, y0, y1), (xa, xb, y0, ya), (xa, xb, yb, y1)):
                            if p[1] - p[0] > 1e-5 and p[3] - p[2] > 1e-5:
                                updated.append((p, active))
                        updated.append(((xa, xb, ya, yb), [*active, (aa, ab, ba, bb, kind, delta)]))
                    rects = updated
                if not any(active for _, active in rects):
                    continue
                for (a, b, c, d), active in rects:
                    factors = np.array([(a, c), (b, c), (b, d), (a, d)])
                    surface = pts[0] + factors @ (pts[[1, 3]] - pts[0])
                    sample_uv = uv[0] + factors @ (uv[[1, 3]] - uv[0])
                    if active:
                        sample_uv = pack(surface, sample_uv, tag, active, a_axis, b_axis)
                    mesh.quad(surface, sample_uv, region if active else tag)
                mesh.faces[i] = None
                break
        faces, uvs, tags = zip(*[(f, u, t) for f, u, t in zip(mesh.faces, mesh.uvs, mesh.tags) if f is not None])
        mesh.faces, mesh.uvs, mesh.tags = list(faces), list(uvs), list(tags)
        assert measured
        print("[weather04] peak absolute BaseColor channel changes", measured)

    return apply
