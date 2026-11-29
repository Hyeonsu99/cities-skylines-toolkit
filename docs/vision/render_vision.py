# -*- coding: utf-8 -*-
"""예상 전경 렌더 (Blender 5.x, Cycles). prep_scene.py 가 만든 _work/ 를 읽는다.

사용:
  blender -b --factory-startup -P docs/vision/render_vision.py -- --import-root C:/Users/johye/Desktop/CitiesSimulator/cs2-import --shot aerial --out docs/vision/a.png
  --shot aerial|street|night   --samples 64   --size 1920x1080   --test (저해상도 빠른 확인)
실제 에셋은 cs2-import/<에셋>/<에셋>.fbx (LOD0, BaseColor) 를 읽기만 한다. _Win(유리)·LOD 는 쓰지 않는다.
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "_work")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


SHOT = arg("--shot", "aerial")
OUT = os.path.abspath(arg("--out", os.path.join(HERE, SHOT + ".png")))
IMPORT_ROOT = arg("--import-root")
SAMPLES = int(arg("--samples", "64"))
RW, RH = (int(v) for v in arg("--size", "1920x1080").split("x"))
TEST = "--test" in argv
NIGHT = SHOT == "night"

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
DATA = json.load(open(os.path.join(WORK, "placements.json"), encoding="utf-8"))
TER = np.load(os.path.join(WORK, "terrain.npz"))


# ---------- 지형 ----------
def grid_mesh(name, h, box, hole=None, img=None, uvbox=None):
    ny, nx = h.shape
    x0, x1, y0, y1 = box
    xs = np.linspace(x0, x1, nx)
    ys = np.linspace(y1, y0, ny)
    X, Y = np.meshgrid(xs, ys)
    verts = np.stack([X.ravel(), Y.ravel(), h.ravel()], 1)
    ii, jj = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1))
    a = (jj * nx + ii).ravel()
    quads = np.stack([a, a + nx, a + nx + 1, a + 1], 1)
    if hole is not None:
        hx0, hx1, hy0, hy1 = hole
        cx = X[:-1, :-1].ravel()
        cy = Y[:-1, :-1].ravel()
        keep = ~((cx > hx0 + 1) & (cx < hx1 - 60) & (cy > hy0 + 60) & (cy < hy1 - 1))
        quads = quads[keep]
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(verts))
    me.vertices.foreach_set("co", verts.astype(np.float32).ravel())
    me.loops.add(quads.size)
    me.loops.foreach_set("vertex_index", quads.astype(np.int32).ravel())
    me.polygons.add(len(quads))
    me.polygons.foreach_set("loop_start", np.arange(0, quads.size, 4, dtype=np.int32))
    me.update(calc_edges=True)
    ux0, ux1, uy0, uy1 = uvbox
    uv = me.uv_layers.new(name="UVMap")
    lv = verts[quads.ravel()]
    uvs = np.stack([(lv[:, 0] - ux0) / (ux1 - ux0), (lv[:, 1] - uy0) / (uy1 - uy0)], 1)
    uv.data.foreach_set("uv", uvs.astype(np.float32).ravel())
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    m = bpy.data.materials.new(name + "_m")
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(img)
    tx.extension = "EXTEND"
    # 위성 사진은 그림자가 이미 들어 있어 약간 밝히고 채도를 낮춘다
    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = 0.95
    hsv.inputs["Value"].default_value = 0.35 if NIGHT else 0.95
    nt.links.new(tx.outputs["Color"], hsv.inputs["Color"])
    nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.95
    ob.data.materials.append(m)
    return ob


nb = TER["near_box"]
grid_mesh("terrain_near", TER["near"], tuple(nb), img=os.path.join(WORK, "sat_near.png"), uvbox=tuple(nb))
fb = tuple(TER["far_box"])
grid_mesh("terrain_far", TER["far"], fb, hole=tuple(nb), img=os.path.join(WORK, "sat_far.jpg"), uvbox=fb)

# 수면은 위성 사진 그대로 쓴다 (24 m 평면은 금강 북안 저지대 들판까지 덮어서 뺐다)


# ---------- 실제 에셋 ----------
def tint_material(m):
    """인스턴스마다 명도·색조를 조금씩 바꿔 같은 건물 반복을 덜 보이게. 발광은 낮에 끈다."""
    nt = m.node_tree
    bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not bsdf:
        return
    link = next((l for l in nt.links if l.to_socket == bsdf.inputs["Base Color"]), None)
    if link:
        src = link.from_socket
        oi = nt.nodes.new("ShaderNodeObjectInfo")
        hsv = nt.nodes.new("ShaderNodeHueSaturation")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["To Min"].default_value = 0.88
        mr.inputs["To Max"].default_value = 1.08
        nt.links.new(oi.outputs["Random"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], hsv.inputs["Value"])
        mh = nt.nodes.new("ShaderNodeMapRange")
        mh.inputs["To Min"].default_value = 0.48
        mh.inputs["To Max"].default_value = 0.52
        sep = nt.nodes.new("ShaderNodeMath")
        sep.operation = "FRACT"
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        mul.inputs[1].default_value = 7.13
        nt.links.new(oi.outputs["Random"], mul.inputs[0])
        nt.links.new(mul.outputs[0], sep.inputs[0])
        nt.links.new(sep.outputs[0], mh.inputs["Value"])
        nt.links.new(mh.outputs["Result"], hsv.inputs["Hue"])
        nt.links.new(src, hsv.inputs["Color"])
        nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])
    # 알파는 컷아웃만 (유리 없음)
    bsdf.inputs["Metallic"].default_value = 0.0
    for l in list(nt.links):
        if l.to_socket in (bsdf.inputs["Metallic"], bsdf.inputs["Roughness"]):
            nt.links.remove(l)
    bsdf.inputs["Roughness"].default_value = 0.75
    bsdf.inputs["Emission Strength"].default_value = 0.0
    if NIGHT and IMPORT_ROOT:
        base = m.name.split(".")[0]
        ep = os.path.join(IMPORT_ROOT, base, base + "_Emissive.png")
        if os.path.exists(ep):
            et = nt.nodes.new("ShaderNodeTexImage")
            et.image = bpy.data.images.load(ep, check_existing=True)
            uvsrc = next((n for n in nt.nodes if n.type == "TEX_IMAGE" and n is not et), None)
            nt.links.new(et.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = 3.0   # 창 실내등 정도, 과발광 금지


ASSET_MESH = {}


def asset_mesh(name):
    if name in ASSET_MESH:
        return ASSET_MESH[name]
    fp = os.path.join(IMPORT_ROOT, name, name + ".fbx")
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=fp)
    new = [o for o in bpy.data.objects if o not in before]
    ob = next(o for o in new if o.type == "MESH")
    for o in new:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    for m in ob.data.materials:
        tint_material(m)
    me = ob.data
    for o in new:
        bpy.data.objects.remove(o, do_unlink=True)
    ASSET_MESH[name] = me
    return me


WIN_MESH = {}


def win_mesh(name):
    """야경 전용: _Win(창) 메시를 유리 대신 불투명 + Emissive 텍스처 발광으로 (CS2 창 실내등 흉내)."""
    if name in WIN_MESH:
        return WIN_MESH[name]
    fp = os.path.join(IMPORT_ROOT, name, name + "_Win.fbx")
    ep = os.path.join(IMPORT_ROOT, name, name + "_Emissive.png")
    if not (os.path.exists(fp) and os.path.exists(ep)):
        WIN_MESH[name] = None
        return None
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=fp)
    new = [o for o in bpy.data.objects if o not in before]
    ob = next((o for o in new if o.type == "MESH"), None)
    if ob is None:
        WIN_MESH[name] = None
        return None
    for o in new:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    m = bpy.data.materials.new(name + "_winlit")
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.03, 0.035, 0.04, 1)
    bsdf.inputs["Roughness"].default_value = 0.6
    et = nt.nodes.new("ShaderNodeTexImage")
    et.image = bpy.data.images.load(ep, check_existing=True)
    nt.links.new(et.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = 2.5
    me = ob.data
    me.materials.clear()
    me.materials.append(m)
    for o in new:
        bpy.data.objects.remove(o, do_unlink=True)
    WIN_MESH[name] = me
    return me


assets = bpy.data.collections.new("assets")
sc.collection.children.link(assets)
for p in DATA["places"]:
    if p["t"] != "asset":
        continue
    me = asset_mesh(p["name"])
    o = bpy.data.objects.new(p["name"], me)
    o.location = (p["x"], p["y"], p["z"] - 0.15)
    o.rotation_euler = (0, 0, p["rot"])
    assets.objects.link(o)
    if NIGHT:
        wme = win_mesh(p["name"])
        if wme:
            w = bpy.data.objects.new(p["name"] + "_win", wme)
            w.location, w.rotation_euler = o.location, o.rotation_euler
            assets.objects.link(w)


# ---------- placeholder 매스 ----------
STYLE = {  # 벽색, 지붕색, 층고(창 띠), 지붕 형태
    "apt": ((0.64, 0.61, 0.56), (0.55, 0.55, 0.55), 2.9, "flat"),
    "school": ((0.78, 0.72, 0.60), (0.50, 0.30, 0.25), 3.6, "flat"),
    "station": ((0.82, 0.82, 0.80), (0.30, 0.33, 0.38), 4.5, "gable"),
    "civic": ((0.84, 0.80, 0.74), (0.35, 0.38, 0.42), 3.8, "gable"),
    "tire": ((0.78, 0.79, 0.80), (0.62, 0.64, 0.66), 0, "flat"),
    "shed": ((0.62, 0.62, 0.60), None, 0, "flat"),
    "block": ((0.58, 0.55, 0.50), (0.55, 0.55, 0.53), 3.3, "flat"),
    "shop2": ((0.83, 0.76, 0.66), (0.52, 0.50, 0.48), 3.3, "flat"),
    "far_res": ((0.60, 0.56, 0.50), None, 3.0, "flat"),
}


def box_geom(p):
    w, d, h = p["w"], p["d"], p["h"]
    c, s = math.cos(p["rot"]), math.sin(p["rot"])
    gable = STYLE[p["style"]][3] == "gable"
    base = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]
    v = []
    for zz in (-1.0, h):
        for u, q in base:
            v.append((p["x"] + u * c - q * s, p["y"] + u * s + q * c, p["z"] + zz))
    f = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    roof = []
    if gable:
        rh = min(w, d) * 0.25
        for u in (-w / 2, w / 2):
            v.append((p["x"] + u * c, p["y"] + u * s, p["z"] + h + rh))
        f += [(4, 5, 9, 8), (6, 7, 8, 9), (5, 6, 9), (7, 4, 8)]
        roof = [4, 5, 6, 7]
    else:
        f.append((4, 5, 6, 7))
        roof = [4]
    return v, f, roof


def build_boxes():
    by = {}
    for p in DATA["places"]:
        if p["t"] == "box":
            by.setdefault(p["style"], []).append(p)
    for style, items in by.items():
        wall, roofc, fh, _ = STYLE[style]
        V, F, COL = [], [], []
        for p in items:
            v, f, roof = box_geom(p)
            o = len(V)
            V += v
            rc = p.get("roof") or roofc or (0.6, 0.6, 0.6)
            rc = tuple(min(1.0, x * 1.05) for x in rc)
            for k, face in enumerate(f):
                F.append(tuple(i + o for i in face))
                COL.append(rc if k in roof else wall)
        me = bpy.data.meshes.new("ph_" + style)
        me.from_pydata(V, [], F)
        me.update()
        at = me.color_attributes.new("col", "FLOAT_COLOR", "FACE")
        for i, cc in enumerate(COL):
            at.data[i].color = (*cc, 1)
        ob = bpy.data.objects.new("ph_" + style, me)
        sc.collection.objects.link(ob)
        m = bpy.data.materials.new("ph_" + style)
        nt = m.node_tree
        bsdf = nt.nodes["Principled BSDF"]
        bsdf.inputs["Roughness"].default_value = 0.85
        an = nt.nodes.new("ShaderNodeAttribute")
        an.attribute_name = "col"
        if fh:
            # 수평 창 띠: 벽면에서만 (z 를 층고로 나눈 소수부)
            geo = nt.nodes.new("ShaderNodeNewGeometry")
            sep = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(geo.outputs["Position"], sep.inputs[0])
            dv = nt.nodes.new("ShaderNodeMath"); dv.operation = "DIVIDE"; dv.inputs[1].default_value = fh
            fr = nt.nodes.new("ShaderNodeMath"); fr.operation = "FRACT"
            pp = nt.nodes.new("ShaderNodeMath"); pp.operation = "PINGPONG"; pp.inputs[1].default_value = 0.5
            gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.2
            nt.links.new(sep.outputs["Z"], dv.inputs[0]); nt.links.new(dv.outputs[0], fr.inputs[0])
            nt.links.new(fr.outputs[0], pp.inputs[0]); nt.links.new(pp.outputs[0], gt.inputs[0])
            nsep = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(geo.outputs["Normal"], nsep.inputs[0])
            ab = nt.nodes.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"
            wl = nt.nodes.new("ShaderNodeMath"); wl.operation = "LESS_THAN"; wl.inputs[1].default_value = 0.3
            nt.links.new(nsep.outputs["Z"], ab.inputs[0]); nt.links.new(ab.outputs[0], wl.inputs[0])
            mk = nt.nodes.new("ShaderNodeMath"); mk.operation = "MULTIPLY"
            nt.links.new(gt.outputs[0], mk.inputs[0]); nt.links.new(wl.outputs[0], mk.inputs[1])
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
            nt.links.new(mk.outputs[0], mix.inputs["Factor"])
            nt.links.new(an.outputs["Color"], mix.inputs["A"])
            mix.inputs["B"].default_value = (0.20, 0.24, 0.27, 1)   # 어두운 불투명 창 띠 (유리 반사 없음)
            nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
            if NIGHT:
                # 창 띠 중 일부만 켜짐 (위치 노이즈), 아주 약하게
                nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35
                nt.links.new(geo.outputs["Position"], nz.inputs["Vector"])
                lit = nt.nodes.new("ShaderNodeMath"); lit.operation = "GREATER_THAN"; lit.inputs[1].default_value = 0.52
                nt.links.new(nz.outputs["Fac"], lit.inputs[0])
                m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"
                nt.links.new(mk.outputs[0], m2.inputs[0]); nt.links.new(lit.outputs[0], m2.inputs[1])
                em = nt.nodes.new("ShaderNodeMath"); em.operation = "MULTIPLY"; em.inputs[1].default_value = 0.18
                nt.links.new(m2.outputs[0], em.inputs[0])
                nt.links.new(em.outputs[0], bsdf.inputs["Emission Strength"])
                bsdf.inputs["Emission Color"].default_value = (1.0, 0.78, 0.5, 1)
        else:
            nt.links.new(an.outputs["Color"], bsdf.inputs["Base Color"])
        ob.data.materials.append(m)


build_boxes()


# ---------- 도로 띠 (OSM 중심선, 지형 위 0.3 m) ----------
def build_roads():
    V, F = [], []
    for rd in DATA.get("roads", []):
        P = np.array(rd["pts"], float)
        if len(P) < 2:
            continue
        hw = rd["w"] / 2
        d = np.gradient(P[:, :2], axis=0)
        d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        nrm = np.stack([-d[:, 1], d[:, 0]], 1)
        o = len(V)
        for (x, y, z), (nx_, ny_) in zip(P, nrm):
            zz = z + (0.35 if rd["hw"] != "motorway" else 0.45)
            V += [(x + nx_ * hw, y + ny_ * hw, zz), (x - nx_ * hw, y - ny_ * hw, zz)]
        for k in range(len(P) - 1):
            a = o + 2 * k
            F.append((a, a + 1, a + 3, a + 2))
    me = bpy.data.meshes.new("roads")
    me.from_pydata(V, [], F)
    ob = bpy.data.objects.new("roads", me)
    sc.collection.objects.link(ob)
    m = bpy.data.materials.new("asphalt")
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.4
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.028, 0.029, 0.031, 1)
    cr.color_ramp.elements[1].color = (0.06, 0.06, 0.06, 1)
    nt.links.new(nz.outputs["Fac"], cr.inputs["Fac"])
    nt.links.new(cr.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.9
    if NIGHT:   # 가로등 불빛 대신 도로면을 아주 약하게
        bsdf.inputs["Emission Color"].default_value = (1.0, 0.72, 0.42, 1)
        bsdf.inputs["Emission Strength"].default_value = 0.02
    me.materials.append(m)


build_roads()


# ---------- 나무 (위성 사진의 녹지 픽셀 위, 상세 구역만) ----------
def build_trees():
    img = bpy.data.images.load(os.path.join(WORK, "sat_near.png"), check_existing=True)
    w, h = img.size
    px = np.array(img.pixels[:], np.float32).reshape(h, w, 4)[::-1]  # 행 0 = 북
    x0, x1, y0, y1 = nb
    near = TER["near"]
    rng = np.random.default_rng(3)
    step = 4  # px (7 m)
    sub = px[::step, ::step, :3]
    r, g, b = sub[..., 0], sub[..., 1], sub[..., 2]
    green = (g > r * 1.08) & (g > b * 1.02) & (g < 0.45)
    jj, ii = np.nonzero(green)
    keep = rng.random(len(jj)) < 0.45
    jj, ii = jj[keep], ii[keep]
    xs = x0 + (ii * step + rng.random(len(ii)) * step) / w * (x1 - x0)
    ys = y1 - (jj * step + rng.random(len(jj)) * step) / h * (y1 - y0)
    ny, nx = near.shape
    ci = np.clip(((xs - x0) / (x1 - x0) * (nx - 1)).astype(int), 0, nx - 1)
    cj = np.clip(((y1 - ys) / (y1 - y0) * (ny - 1)).astype(int), 0, ny - 1)
    zs = near[cj, ci]
    ok = zs > 24.5
    pts = np.stack([xs, ys, zs], 1)[ok]
    # 도로 띠·건물 위 나무는 뺀다
    from mathutils.kdtree import KDTree
    blk = [(p["x"], p["y"], 9.0) for p in DATA["places"] if p["t"] == "asset"]
    blk += [(p["x"], p["y"], max(p["w"], p["d"]) * 0.6) for p in DATA["places"] if p["t"] == "box"]
    for rd in DATA.get("roads", []):
        blk += [(q[0], q[1], rd["w"] / 2 + 1.5) for q in rd["pts"]]
    kd = KDTree(len(blk))
    for i, (bx, by, _) in enumerate(blk):
        kd.insert((bx, by, 0), i)
    kd.balance()
    rmax = max(b[2] for b in blk)
    keep = []
    for k, (x, y, _) in enumerate(pts):
        hit = False
        for (_, i, dist) in kd.find_range((x, y, 0), rmax):
            if dist < blk[i][2]:
                hit = True
                break
        keep.append(not hit)
    pts = pts[np.array(keep, bool)]
    # 3가지 크기 나무, 각 정점마다 인스턴스
    tm = bpy.data.materials.new("tree")
    tb = tm.node_tree.nodes["Principled BSDF"]
    tb.inputs["Base Color"].default_value = (0.05, 0.10, 0.035, 1)
    tb.inputs["Roughness"].default_value = 0.9
    tnt = tm.node_tree
    oi = tnt.nodes.new("ShaderNodeObjectInfo")
    ramp = tnt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.045, 0.085, 0.03, 1)
    ramp.color_ramp.elements[1].color = (0.11, 0.15, 0.05, 1)
    tnt.links.new(oi.outputs["Random"], ramp.inputs["Fac"])
    tnt.links.new(ramp.outputs["Color"], tb.inputs["Base Color"])
    for k, (rad, hh) in enumerate(((2.6, 7.0), (3.4, 9.5), (2.0, 5.5))):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rad, location=(0, 0, 0))
        t = bpy.context.object
        t.scale = (1, 1, hh * 0.75 / (2 * rad))
        t.location = (0, 0, hh * 0.62)
        bpy.ops.object.transform_apply(location=True, scale=True)
        bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.22, depth=hh * 0.4, location=(0, 0, hh * 0.2))
        tr = bpy.context.object
        trm = bpy.data.materials.new("trunk")
        trm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.12, 0.08, 0.05, 1)
        tr.data.materials.append(trm)
        t.data.materials.append(tm)
        tr.select_set(True)
        t.select_set(True)
        bpy.context.view_layer.objects.active = t
        bpy.ops.object.join()
        t.name = "tree_proto_%d" % k
        sel = pts[k::3]
        me = bpy.data.meshes.new("tree_pts_%d" % k)
        me.from_pydata([tuple(v) for v in sel], [], [])
        holder = bpy.data.objects.new("trees_%d" % k, me)
        sc.collection.objects.link(holder)
        holder.instance_type = "VERTS"
        t.parent = holder
        t.hide_render = False
    print("trees:", len(pts))


if not TEST or "--trees" in argv:
    build_trees()

# ---------- 조명·카메라 ----------
world = bpy.data.worlds.new("w")
sc.world = world
wn = world.node_tree
bg = wn.nodes["Background"]
sky = wn.nodes.new("ShaderNodeTexSky")
try:
    sky.sky_type = "NISHITA"
except Exception:
    pass
sun_el = math.radians(8 if NIGHT else 38)
sun_az = math.radians(215)
try:
    sky.sun_elevation = sun_el if not NIGHT else math.radians(-4)
    sky.sun_rotation = sun_az
    sky.altitude = 300
    sky.air_density = 1.6
    sky.dust_density = 2.5
except Exception:
    pass
wn.links.new(sky.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 0.02 if NIGHT else 0.22

sun = bpy.data.lights.new("sun", "SUN")
sun.energy = 0.0 if NIGHT else 3.2
sun.angle = math.radians(1.5)
sun_ob = bpy.data.objects.new("sun", sun)
sc.collection.objects.link(sun_ob)
sun_ob.rotation_euler = (math.pi / 2 - sun_el, 0, sun_az + math.pi / 2)
if NIGHT:
    moon = bpy.data.lights.new("moon", "SUN")
    moon.energy = 0.35
    moon.color = (0.6, 0.7, 1.0)
    mo = bpy.data.objects.new("moon", moon)
    sc.collection.objects.link(mo)
    mo.rotation_euler = (math.radians(40), 0, math.radians(120))

# 카메라 (게임 좌표 m). 톨게이트·시작 타일 기준.
toll = next(p for p in DATA["places"] if p.get("kind") == "tollgate")
TX, TY, TZ = toll["x"], toll["y"], toll["z"]
CAMS = {
    # 시작 타일 남동쪽 상공에서 북서(톨게이트·신탄진 시가지·금강) 방향
    "aerial": ((TX + 900, TY - 780, TZ + 600), (TX + 160, TY + 120, TZ), 30),
    "night": ((TX + 900, TY - 780, TZ + 560), (TX + 180, TY + 180, TZ), 30),
}
street = arg("--street-cam")
if street:
    v = [float(t) for t in street.split(",")]
    CAMS["street"] = ((v[0], v[1], v[2]), (v[3], v[4], v[5]), v[6] if len(v) > 6 else 28)
cam_p, tgt, lens = CAMS[SHOT]
cd = bpy.data.cameras.new("cam")
cd.lens = lens
cd.clip_start = 0.5
cd.clip_end = 30000
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
sc.camera = cam
cam.location = Vector(cam_p)
cam.rotation_euler = (Vector(tgt) - Vector(cam_p)).to_track_quat("-Z", "Y").to_euler()

# 원경 안개: 지면~1.4 km 높이 상자 볼륨 (월드 볼륨은 햇빛·하늘까지 막아 검게 나온다)
if not TEST and not NIGHT:
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 700))
    fog = bpy.context.object
    fog.name = "haze"
    fog.scale = (40000, 40000, 1400)
    fm = bpy.data.materials.new("haze")
    fnt = fm.node_tree
    fnt.nodes.remove(fnt.nodes["Principled BSDF"])
    vol = fnt.nodes.new("ShaderNodeVolumeScatter")
    vol.inputs["Density"].default_value = 0.000022
    vol.inputs["Color"].default_value = (0.80, 0.86, 0.95, 1)
    fnt.links.new(vol.outputs[0], fnt.nodes["Material Output"].inputs["Volume"])
    fog.data.materials.append(fm)
    fog.visible_shadow = False

# ---------- 렌더 ----------
sc.render.engine = "CYCLES"
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for dev in (() if "--cpu" in argv else ("OPTIX", "CUDA", "HIP", "ONEAPI")):
        try:
            prefs.compute_device_type = dev
            prefs.get_devices()
            if any(d.type == dev for d in prefs.devices):
                for d in prefs.devices:
                    d.use = True
                sc.cycles.device = "GPU"
                print("GPU:", dev)
                break
        except Exception:
            continue
except Exception as e:
    print("GPU 설정 실패:", e)
sc.cycles.samples = 16 if TEST else SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.render.resolution_x, sc.render.resolution_y = (RW // 3, RH // 3) if TEST else (RW, RH)
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Punchy" if not NIGHT else "AgX - Medium High Contrast"
sc.view_settings.exposure = -0.5 if not NIGHT else 0.3
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
if "--labels-only" not in argv:
    bpy.ops.render.render(write_still=True)

# 라벨 좌표 (caption.py 가 그린다): 화면 안에 들어온 주요 지점
from bpy_extras.object_utils import world_to_camera_view
bpy.context.view_layer.update()   # labels-only 일 때 카메라 행렬 갱신
labels = []
keys = [("tollgate", "신탄진IC 톨게이트 (실제 에셋)", 12), ("exllu", "금강엑슬루타워 (실제 에셋)", 60), ("civic", "석봉동 행정복지센터 (실제 에셋)", 15)]
for kind, text, dz in keys:
    ps = [p for p in DATA["places"] if p.get("kind") == kind]
    if ps:
        x = sum(p["x"] for p in ps) / len(ps); y = sum(p["y"] for p in ps) / len(ps); z = max(p["z"] for p in ps) + dz
        labels.append((text, x, y, z))
for mk in DATA.get("marks", []):
    labels.append((mk["text"], mk["x"], mk["y"], mk["z"]))
labels.append(("시작 타일 (신탄진IC 동쪽, 추정 열 16~18·행 15~17)", TX + 700, TY - 40, TZ + 30))   # 타일 서쪽 끝 x≈2805 m 안쪽
out = []
for text, x, y, z in (labels if SHOT != "street" else []):   # 눈높이 컷은 가림 판정이 없어 라벨 생략
    v = world_to_camera_view(sc, cam, Vector((x, y, z)))
    if 0.02 < v.x < 0.98 and 0.05 < v.y < 0.98 and v.z > 0:
        out.append({"text": text, "u": v.x, "v": 1 - v.y})
json.dump(out, open(OUT + ".labels.json", "w", encoding="utf-8"), ensure_ascii=False)
print("labels:", [(t, round(world_to_camera_view(sc, cam, Vector((x, y, z))).x, 2), round(world_to_camera_view(sc, cam, Vector((x, y, z))).y, 2)) for t, x, y, z in labels])
print("saved", OUT)
