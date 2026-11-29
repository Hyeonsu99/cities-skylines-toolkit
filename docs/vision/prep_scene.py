# -*- coding: utf-8 -*-
"""예상 전경 장면 준비 (일반 Python: numpy + Pillow).

지형(높이맵)·위성 오버레이를 잘라 _work/ 에 저장하고, OSM 건물 윤곽마다
실제 에셋(cs2-import FBX) 또는 placeholder 매스를 골라 placements.json 을 만든다.
좌표: 게임 맵(14.336 km) 중심 원점, x=동, y=북 (m). 위경도 → 게임 좌표는 1.45배 확대.

사용:
  python docs/vision/prep_scene.py --data-root C:/Users/johye/Desktop/CitiesSimulator
  (--data-root: maps/sintanjin_jeonmin/*.png 가 있는 폴더. 생성물이라 git 에 없다)
"""
import argparse
import json
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
META = json.load(open(os.path.join(REPO, "maps/sintanjin_jeonmin/map_metadata.json"), encoding="utf-8"))
B = META["bounds"]
W, E, N, S = B["lon_west"], B["lon_east"], B["lat_north"], B["lat_south"]
MAP = 14336.0
SC = 1.45                      # 실측 → 게임 확대 배율
NEAR = (900.0, 4300.0, 1500.0, 5400.0)   # 상세 구역 x0 x1 y0 y1 (신탄진IC·시작 타일·신탄진 시가지)


def xy(lat, lon):
    return ((lon - W) / (E - W) - 0.5) * MAP, (0.5 - (N - lat) / (N - S)) * MAP


def load_osm(path):
    """Overpass JSON. 노드 참조만 있는 way(osm_area.json)는 geometry 를 채우고, 관계는 outer way 를 펼친다."""
    if not os.path.exists(path):
        return []
    els = json.load(open(path, encoding="utf-8"))["elements"]
    nd = {e["id"]: e for e in els if e["type"] == "node"}
    ways = {}
    for e in els:
        if e["type"] == "way" and "geometry" not in e and "nodes" in e:
            e["geometry"] = [nd[i] for i in e["nodes"] if i in nd]
        if e["type"] == "way":
            ways[e["id"]] = e
    out = [e for e in els if e["type"] != "node" or e.get("tags")]
    for e in els:
        if e["type"] == "relation":
            for m in e.get("members", []):
                g = m.get("geometry") or (ways.get(m["ref"], {}).get("geometry") if m.get("type") == "way" else None)
                if g and m.get("role", "outer") == "outer":
                    out.append({"type": "way", "geometry": g, "tags": e.get("tags", {})})
    return out


def ring(el):
    g = el.get("geometry") or []
    return [xy(p["lat"], p["lon"]) for p in g if p]


def obb(pts):
    """최소 면적 회전 사각형: (cx, cy, 장변, 단변, 각도 rad(장변 방향))."""
    p = np.array(pts[:-1] if len(pts) > 3 and pts[0] == pts[-1] else pts)
    best = None
    for i in range(len(p)):
        d = p[(i + 1) % len(p)] - p[i]
        if not d.any():
            continue
        a = math.atan2(d[1], d[0])
        c, s = math.cos(a), math.sin(a)
        q = p @ np.array([[c, -s], [s, c]])
        lo, hi = q.min(0), q.max(0)
        ar = (hi - lo).prod()
        if best is None or ar < best[0]:
            mid = (lo + hi) / 2
            cx, cy = mid @ np.array([[c, s], [-s, c]])  # 역회전
            w, h = hi - lo
            best = (ar, cx, cy, w, h, a)
    _, cx, cy, w, h, a = best
    if h > w:
        w, h, a = h, w, a + math.pi / 2
    return float(cx), float(cy), float(w), float(h), a


class Terrain:
    def __init__(self, root):
        im = Image.open(os.path.join(root, "maps/sintanjin_jeonmin/heightmap_cs2_4096_1024m.png"))
        self.h = np.asarray(im).astype(np.float32) / 65535.0 * 1024.0   # 행 0 = 북쪽

    def z(self, x, y):
        n = self.h.shape[0]
        c = (x / MAP + 0.5) * n - 0.5
        r = (0.5 - y / MAP) * n - 0.5
        c0, r0 = int(np.clip(math.floor(c), 0, n - 2)), int(np.clip(math.floor(r), 0, n - 2))
        fc, fr = c - c0, r - r0
        a = self.h[r0:r0 + 2, c0:c0 + 2]
        return float(a[0, 0] * (1 - fc) * (1 - fr) + a[0, 1] * fc * (1 - fr) + a[1, 0] * (1 - fc) * fr + a[1, 1] * fc * fr)

    def crop(self, box, step):
        x0, x1, y0, y1 = box
        nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
        out = np.empty((ny, nx), np.float32)
        for j in range(ny):
            for i in range(nx):
                out[j, i] = self.z(x0 + i * step, y1 - j * step)
        return out


def sat_crop(root, box, px_per_m):
    im = Image.open(os.path.join(root, "maps/sintanjin_jeonmin/satellite_overlay_8192.png"))
    s = im.size[0] / MAP
    x0, x1, y0, y1 = box
    c = im.crop((int((x0 + MAP / 2) * s), int((MAP / 2 - y1) * s), int((x1 + MAP / 2) * s), int((MAP / 2 - y0) * s)))
    return c.resize((int((x1 - x0) * px_per_m), int((y1 - y0) * px_per_m)), Image.LANCZOS), im


class Roads:
    """OSM 도로 점 집합. 가까운 도로까지의 거리·방향, 간선 여부."""
    MAJOR = {"motorway", "trunk", "primary", "secondary", "motorway_link", "trunk_link", "primary_link"}

    def __init__(self, elements):
        pts, major = [], []
        for e in elements:
            t = e.get("tags", {})
            hw = t.get("highway")
            if not hw or hw in ("footway", "path", "steps", "cycleway", "track"):
                continue
            r = ring(e)
            for (ax, ay), (bx, by) in zip(r, r[1:]):
                n = max(1, int(math.hypot(bx - ax, by - ay) / 4))
                for k in range(n):
                    pts.append((ax + (bx - ax) * k / n, ay + (by - ay) * k / n))
                    major.append(hw in self.MAJOR)
        self.p = np.array(pts) if pts else np.zeros((0, 2))
        self.major = np.array(major, bool)

    def nearest(self, x, y, r=80):
        if not len(self.p):
            return None
        d = np.hypot(self.p[:, 0] - x, self.p[:, 1] - y)
        i = int(d.argmin())
        return (float(d[i]), self.p[i] - (x, y), bool(self.major[i])) if d[i] < r else None


# 실제 에셋 (cs2-import 폴더 이름). 크기는 대략 m (폭, 깊이).
HOUSES = ["SintanjinHouse01_L1_2x3", "SintanjinHouse02_L1_2x2", "SintanjinHouse03_L1_2x2", "SintanjinHouse04_L1_2x2"]
VILLAS = ["SintanjinVillaA01_L1_2x3", "SintanjinVillaB01_L1_2x3", "SintanjinVillaC01_L1_2x3", "SintanjinVillaD01_L1_3x3"]
SHOPS = ["SintanjinCornerShop01_L1_2x2"]
EXLLU = ["HighriseTower%03d_L1_5x%d" % (i, 6 if i in (105, 106, 107, 108) else 4) for i in range(101, 113)]

# 로드맵 placeholder (아직 없는 에셋). 위경도는 OSM/프로젝트 문서 기준, osm_poi.json 이 있으면 그 위치를 우선.
LANDMARKS = [
    # (id, 이름, lat, lon, 폭, 깊이, 높이, 방위(도), 스타일)
    ("station", "신탄진역(placeholder)", 36.44535, 127.43082, 60, 18, 9, -8, "station"),
    ("restarea", "신탄진휴게소(placeholder)", 36.45605, 127.41755, 70, 24, 7, -12, "civic"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-root", default=REPO)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rnd = random.Random(a.seed)
    work = os.path.join(HERE, "_work")
    os.makedirs(work, exist_ok=True)
    osm_dir = os.path.join(HERE, "osm")

    ter = Terrain(a.data_root)
    # 지형: 상세 구역 3.5 m 격자 + 전체 맵 28 m 격자
    near_h = ter.crop(NEAR, 3.5)
    far_box = (-MAP / 2, MAP / 2, -MAP / 2, MAP / 2)
    far_h = ter.h[::8, ::8].copy()
    np.savez_compressed(os.path.join(work, "terrain.npz"), near=near_h, near_box=np.array(NEAR), near_step=3.5,
                        far=far_h, far_box=np.array(far_box))
    sat_n, sat_full = sat_crop(a.data_root, NEAR, 1 / 1.75)
    sat_n.save(os.path.join(work, "sat_near.png"))
    sat_full.resize((4096, 4096), Image.LANCZOS).save(os.path.join(work, "sat_far.jpg"), quality=92)
    sat_px = np.asarray(sat_full)
    ss = sat_full.size[0] / MAP

    def sat_rgb(x, y):
        c, r = int((x + MAP / 2) * ss), int((MAP / 2 - y) * ss)
        n = sat_px.shape[0]
        c, r = min(max(c, 2), n - 3), min(max(r, 2), n - 3)
        return sat_px[r - 2:r + 3, c - 2:c + 3].reshape(-1, 3).mean(0) / 255.0

    rpath = os.path.join(a.data_root, "maps/sintanjin_jeonmin/_imagery_cache/roads_osm.json")
    roads = Roads(load_osm(rpath))
    area = load_osm(os.path.join(a.data_root, "maps/sintanjin_jeonmin/_cache/osm_area.json"))
    bld = load_osm(os.path.join(osm_dir, "osm_bld.json"))
    poi = load_osm(os.path.join(osm_dir, "osm_poi.json"))

    industrial = []
    for e in area:
        if e.get("tags", {}).get("landuse") == "industrial" and e.get("geometry"):
            r = ring(e)
            if len(r) > 2:
                industrial.append(r)

    def in_poly(x, y, poly):
        ins = False
        for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
            if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay + 1e-12) + ax:
                ins = not ins
        return ins

    def is_ind(x, y):
        return any(in_poly(x, y, p) for p in industrial if min(q[0] for q in p) < x < max(q[0] for q in p))

    places = []
    exllu_c = xy(36.451347, 127.419711)
    seokbong = xy(36.45068, 127.42325)
    toll = xy(36.43942, 127.42217)
    keepout = [(exllu_c, 230), (seokbong, 70), (toll, 80)]

    def add_asset(name, x, y, rot, kind):
        places.append({"t": "asset", "name": name, "x": x, "y": y, "z": ter.z(x, y), "rot": rot, "kind": kind})

    # 1) 실제 위치가 있는 에셋
    add_asset("SintanjinTollgate_L1_6x4", toll[0], toll[1], math.radians(-276.6), "tollgate")
    add_asset("SeokbongWelfareCenter_L1_7x9", seokbong[0], seokbong[1], math.radians(11.2), "civic")
    # 엑슬루타워 12개 동: 단지 중심 둘레 3열 배치 (실제 동 배치는 미반영, 예상 전경용)
    for k, nm in enumerate(EXLLU):
        row, col = divmod(k, 4)
        lx, ly = (col - 1.5) * 70 + (row % 2) * 18, (row - 1) * 75
        rot = math.radians(-12)
        c, s = math.cos(rot), math.sin(rot)
        add_asset(nm, exllu_c[0] + lx * c - ly * s, exllu_c[1] + lx * s + ly * c, rot, "exllu")

    # 2) 로드맵 placeholder: OSM 학교·역·휴게소·한국타이어·아파트
    named = {}
    for e in poi:
        t = e.get("tags", {})
        r = ring(e) if e.get("geometry") else ([xy(e["lat"], e["lon"])] if "lat" in e else [])
        if not r:
            continue
        if t.get("amenity") in ("school", "university") and len(r) > 2:
            cx, cy, w, h, ang = obb(r)
            kind = "university" if t.get("amenity") == "university" else "school"
            if kind == "school":
                bw, bd = min(w * 0.55, 90), min(max(h * 0.22, 14), 18)
                places.append({"t": "box", "style": "school", "x": cx + math.cos(ang + math.pi / 2) * h * 0.3,
                               "y": cy + math.sin(ang + math.pi / 2) * h * 0.3, "w": bw, "d": bd, "h": 16, "rot": ang,
                               "label": "학교(placeholder) " + (t.get("name") or "")})
            keepout.append(((cx, cy), max(w, h) * 0.5))
        elif t.get("railway") == "station" and "신탄진" in (t.get("name") or ""):
            named["station"] = r[0] if len(r) == 1 else obb(r)[:2]
        elif t.get("highway") == "services" and "신탄진" in (t.get("name") or ""):
            named["restarea"] = r[0] if len(r) == 1 else obb(r)[:2]
        elif "한국타이어" in (t.get("name") or "") or "Hankook" in (t.get("name") or ""):
            if len(r) > 2:
                cx, cy, w, h, ang = obb(r)
                for i in range(3):
                    places.append({"t": "box", "style": "tire", "x": cx + math.cos(ang) * (i - 1) * w * 0.28,
                                   "y": cy + math.sin(ang) * (i - 1) * w * 0.28, "w": w * 0.24, "d": h * 0.6,
                                   "h": 18 + 6 * i, "rot": ang, "label": "한국타이어 대전공장(placeholder)"})
        elif t.get("building") == "apartments" and len(r) > 2:
            cx, cy, w, h, ang = obb(r)
            if NEAR[0] < cx < NEAR[1] and NEAR[2] < cy < NEAR[3]:
                continue                      # 상세 구역은 아래 건물 루프에서
            lv = t.get("building:levels")
            hh = float(lv) * 2.9 if lv and lv.replace(".", "").isdigit() else rnd.choice([45, 52, 58, 70])
            places.append({"t": "box", "style": "apt", "x": cx, "y": cy, "w": max(w / SC, 20), "d": min(max(h / SC, 11), 17), "h": hh,
                           "rot": ang, "label": "아파트(placeholder, 엑스포·관평 등)"})
    for lid, label, lat, lon, w, d, h, brg, style in LANDMARKS:
        x, y = named.get(lid, xy(lat, lon))
        places.append({"t": "box", "style": style, "x": x, "y": y, "w": w, "d": d, "h": h,
                       "rot": math.radians(-brg), "label": label})
        keepout.append(((x, y), 45))

    # 3) 상세 구역 OSM 건물 윤곽 → 실제 에셋 / placeholder
    counts = {}
    footprints = []
    x0, x1, y0, y1 = NEAR
    for e in bld:
        t = e.get("tags", {})
        r = ring(e)
        if len(r) < 4:
            continue
        cx, cy, w, h, ang = obb(r)
        if not (x0 + 30 < cx < x1 - 30 and y0 + 30 < cy < y1 - 30):
            continue
        if any(math.hypot(cx - k[0][0], cy - k[0][1]) < k[1] for k in keepout):
            continue
        rw, rh = w / SC, h / SC            # 실측 크기 (게임에서 에셋은 실측 크기)
        a_real = rw * rh
        btype = t.get("building", "yes")
        lv = t.get("building:levels")
        nr = roads.nearest(cx, cy)
        # 정면(-Y)이 가장 가까운 도로를 보게: 장변/단변 축 중 도로 쪽 방향
        if nr:
            dx, dy = nr[1]
            face = math.atan2(dy, dx)
        else:
            face = ang - math.pi / 2
        # 에셋 회전: 로컬 -Y 가 face 방향 → rot = face + 90°, 윤곽 축에 스냅
        rot = face + math.pi / 2
        snap = ang + round((rot - ang) / (math.pi / 2)) * (math.pi / 2)
        major = bool(nr and nr[2] and nr[0] < 28)
        ind = btype in ("industrial", "warehouse", "factory") or (a_real > 500 and is_ind(cx, cy))
        footprints.append((cx, cy, max(w, h) * 0.6))
        if btype == "apartments" and a_real > 250:
            hh = float(lv) * 2.9 if lv and lv.replace(".", "").isdigit() else rnd.choice([40, 46, 52, 58])
            places.append({"t": "box", "style": "apt", "x": cx, "y": cy, "w": max(w / SC, 20), "d": min(max(h / SC, 11), 17), "h": hh,
                           "rot": ang, "label": "아파트(placeholder)"})
            kind = "ph_apt"
        elif btype in ("school", "kindergarten"):
            places.append({"t": "box", "style": "school", "x": cx, "y": cy, "w": w * 0.95, "d": h * 0.95, "h": 15,
                           "rot": ang, "label": "학교(placeholder)"})
            kind = "ph_school"
        elif ind or a_real > 900:
            col = sat_rgb(cx, cy)
            hh = float(lv) * 4 if lv and lv.isdigit() else (rnd.uniform(7, 12) if ind else rnd.uniform(10, 22))
            places.append({"t": "box", "style": "shed" if ind else "block", "x": cx, "y": cy, "w": w * 0.92, "d": h * 0.92,
                           "h": hh, "rot": ang, "roof": [float(v) for v in col],
                           "label": "공장·대형 건물(placeholder)"})
            kind = "ph_large"
        elif a_real < 25:
            continue                        # 창고·부속 건물: 생략
        elif major and a_real < 260 and rnd.random() < 0.7:
            add_asset(rnd.choice(SHOPS), cx, cy, snap, "shop")
            kind = "shop"
        elif a_real < 150:
            add_asset(rnd.choice(HOUSES), cx, cy, snap + (math.pi if rnd.random() < 0.15 and not nr else 0), "house")
            kind = "house"
        elif a_real < 380:
            add_asset(rnd.choice(VILLAS if rnd.random() < 0.75 else HOUSES), cx, cy, snap, "villa")
            kind = "villa"
        else:
            # 중대형: 근린상가 변형(02~03) 또는 오피스 placeholder
            hh = float(lv) * 3.3 if lv and lv.isdigit() else rnd.choice([10, 13, 16, 20])
            places.append({"t": "box", "style": "shop2" if major else "block", "x": cx, "y": cy, "w": w * 0.9 / SC * 1.2,
                           "d": h * 0.9 / SC * 1.2, "h": hh, "rot": ang, "label": "근린상가 02~03·중형 건물(placeholder)"})
            kind = "ph_mid"
        counts[kind] = counts.get(kind, 0) + 1

    # 3b) 상세 구역 저층 주택가: OSM 에 개별 건물이 거의 없어 주거·상업 용지 안을 필지 간격으로 채운다.
    #     도로·철도·녹지(위성 초록)·수면·학교·기존 윤곽을 피하고, 정면은 가장 가까운 도로를 본다.
    rail = []
    for e in area:
        if e.get("tags", {}).get("railway") in ("rail", "light_rail") and e.get("geometry"):
            r = ring(e)
            for (ax, ay), (bx, by) in zip(r, r[1:]):
                n = max(1, int(math.hypot(bx - ax, by - ay) / 5))
                rail += [(ax + (bx - ax) * k / n, ay + (by - ay) * k / n) for k in range(n)]
    rail = np.array(rail) if rail else np.zeros((0, 2))
    inb = lambda P: P[(P[:, 0] > x0 - 100) & (P[:, 0] < x1 + 100) & (P[:, 1] > y0 - 100) & (P[:, 1] < y1 + 100)]
    rail = inb(rail)
    sel = (roads.p[:, 0] > x0 - 100) & (roads.p[:, 0] < x1 + 100) & (roads.p[:, 1] > y0 - 100) & (roads.p[:, 1] < y1 + 100)
    roads.p, roads.major = roads.p[sel], roads.major[sel]
    # 시가지 판별: 위성 사진 국소 명암 편차가 크고(지붕이 촘촘) 어두운 초록(숲)이 아닌 곳
    na = np.asarray(sat_n.convert("RGB")).astype(np.float32) / 255
    lum = na.mean(2)
    blur = lambda arr, r: np.asarray(Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32) / 255
    m1, m2 = blur(lum, 5), blur(lum * lum, 5)
    std = np.sqrt(np.clip(m2 - m1 * m1, 0, None))
    veg = ((na[..., 1] > na[..., 0] * 1.05) & (na[..., 1] > na[..., 2]) & (lum < 0.30)).astype(np.float32)
    built = blur(((std > 0.09) & (blur(veg, 6) < 0.4)).astype(np.float32), 4)
    bs = sat_n.size[0] / (x1 - x0)

    def built_at(x, y):
        c, r = int((x - x0) * bs), int((y1 - y) * bs)
        return float(built[min(max(r, 0), built.shape[0] - 1), min(max(c, 0), built.shape[1] - 1)])

    comm = []
    for e in area:
        if e.get("tags", {}).get("landuse") == "commercial" and e.get("geometry"):
            r = ring(e)
            if len(r) > 3:
                comm.append(r)
    # 도로 띠 (상세 구역): 중심선 + 폭(m). 렌더에서 지형 위 아스팔트로 깐다.
    WID = {"motorway": 22, "trunk": 18, "primary": 15, "secondary": 12, "tertiary": 10, "motorway_link": 8,
           "trunk_link": 8, "primary_link": 8, "residential": 6.5, "unclassified": 6.5, "living_street": 5, "service": 4.5}
    road_lines = []
    for e in load_osm(rpath):
        hw = e.get("tags", {}).get("highway")
        if hw not in WID or e.get("tags", {}).get("bridge") == "yes":
            continue
        r = [q for q in ring(e)]
        if not any(x0 - 50 < q[0] < x1 + 50 and y0 - 50 < q[1] < y1 + 50 for q in r):
            continue
        dense = []
        for (ax, ay), (bx, by) in zip(r, r[1:]):
            n = max(1, int(math.hypot(bx - ax, by - ay) / 6))
            dense += [(ax + (bx - ax) * k / n, ay + (by - ay) * k / n) for k in range(n)]
        dense.append(r[-1])
        road_lines.append({"w": WID[hw], "hw": hw, "pts": [(round(x, 2), round(y, 2), round(ter.z(x, y), 2)) for x, y in dense]})

    # 점유 격자 (1 m): 도로 띠·철도·기존 윤곽·keepout 을 막고, 필지를 놓을 때마다 채운다.
    G = 1.0
    gw, gh = int((x1 - x0) / G) + 1, int((y1 - y0) / G) + 1
    occ_im = Image.new("L", (gw, gh), 0)
    dr = ImageDraw.Draw(occ_im)
    to_g = lambda x, y: ((x - x0) / G, (y1 - y) / G)
    for rd in road_lines:
        dr.line([to_g(q[0], q[1]) for q in rd["pts"]], fill=255, width=int(rd["w"] + 3))
    if len(rail):
        for q in rail:
            cx_, cy_ = to_g(q[0], q[1])
            dr.ellipse((cx_ - 12, cy_ - 12, cx_ + 12, cy_ + 12), fill=255)
    for (kx, ky), kr in keepout:
        cx_, cy_ = to_g(kx, ky)
        dr.ellipse((cx_ - kr, cy_ - kr, cx_ + kr, cy_ + kr), fill=255)
    for p in places:
        if p["t"] == "box" and x0 < p["x"] < x1 and y0 < p["y"] < y1:
            c, s_ = math.cos(p["rot"]), math.sin(p["rot"])
            dr.polygon([to_g(p["x"] + u * c - v * s_, p["y"] + u * s_ + v * c) for u, v in
                        ((-p["w"] / 2 - 2, -p["d"] / 2 - 2), (p["w"] / 2 + 2, -p["d"] / 2 - 2), (p["w"] / 2 + 2, p["d"] / 2 + 2), (-p["w"] / 2 - 2, p["d"] / 2 + 2))], fill=255)
    occ = np.asarray(occ_im).copy() > 0

    def lot_cells(cx, cy, rot, w, d):
        c, s_ = math.cos(rot), math.sin(rot)
        us, vs = np.meshgrid(np.arange(-w / 2, w / 2 + 0.01, 1.0), np.arange(-d / 2, d / 2 + 0.01, 1.0))
        xs_, ys_ = cx + us * c - vs * s_, cy + us * s_ + vs * c
        ci = ((xs_ - x0) / G).astype(int).ravel()
        ri = ((y1 - ys_) / G).astype(int).ravel()
        if ci.min() < 0 or ri.min() < 0 or ci.max() >= gw or ri.max() >= gh:
            return None
        return ri, ci

    # 필지 크기 (m, 셀 8 m): 폭 × 깊이. 에셋 실제 크기보다 약간 크게.
    LOTSZ = {"2x2": (15, 15), "2x3": (15, 22), "3x3": (22, 22)}
    FRONT = ("primary", "secondary", "tertiary", "residential", "unclassified", "living_street")
    rd_order = sorted([rd for rd in road_lines if rd["hw"] in FRONT], key=lambda rd: -rd["w"])  # 큰길 먼저 (상가)
    for rd in rd_order:
        P = np.array([q[:2] for q in rd["pts"]])
        if len(P) < 2:
            continue
        seg = np.diff(P, axis=0)
        L = np.concatenate([[0], np.cumsum(np.hypot(seg[:, 0], seg[:, 1]))])
        major = rd["hw"] in ("primary", "secondary", "tertiary")
        for side in (1, -1):
            pos = rnd.uniform(2, 8)
            while pos < L[-1] - 4:
                k = min(int(np.searchsorted(L, pos)) - 1, len(seg) - 1)
                k = max(k, 0)
                t_ = (pos - L[k]) / max(L[k + 1] - L[k], 1e-6)
                bx, by = P[k] + seg[k] * t_
                dx, dy = seg[k] / (np.hypot(*seg[k]) + 1e-9)
                nx_, ny_ = -dy * side, dx * side           # 도로에서 필지 쪽 법선
                u = rnd.random()
                ind_lot = is_ind(bx + nx_ * 15, by + ny_ * 15)
                if ind_lot:
                    name, kind, lw, ld = None, "shed", rnd.uniform(24, 36), rnd.uniform(16, 26)
                elif major and u < 0.6:
                    name, kind = rnd.choice(SHOPS), "shop"
                elif u < 0.55:
                    name, kind = rnd.choice(HOUSES), "house"
                else:
                    name, kind = rnd.choice(VILLAS), "villa"
                if name:
                    lw, ld = LOTSZ[name.rsplit("_", 1)[1]]
                off = rd["w"] / 2 + 1.5 + ld / 2
                cx, cy = bx + nx_ * off, by + ny_ * off
                # 로컬 -Y(정면)가 도로를 보게: 로컬 +Y = 법선 n
                rot = math.atan2(-nx_, ny_)
                ok = built_at(cx, cy) >= 0.45 and ter.z(cx, cy) > 25.0
                if ok:
                    col = sat_rgb(cx, cy)
                    ok = not (col[1] > col[0] * 1.06 and col[1] > col[2] and col.sum() < 1.2)
                cells = lot_cells(cx, cy, rot, lw, ld) if ok else None
                if cells is not None and not occ[cells].any():
                    occ[cells] = True
                    if kind == "shed":
                        places.append({"t": "box", "style": "shed", "x": cx, "y": cy, "w": lw - 2, "d": ld - 2,
                                       "h": rnd.uniform(7, 11), "rot": rot, "roof": [float(v) for v in col],
                                       "label": "공장(placeholder)"})
                    else:
                        add_asset(name, cx, cy, rot, kind)
                    counts["lot_" + kind] = counts.get("lot_" + kind, 0) + 1
                    pos += lw + rnd.uniform(0.5, 2.5)
                else:
                    pos += 3.0
    # 3c) OSM 에 없는 골목 안쪽: 남은 시가지를 격자로 채운다 (점유 격자로 겹침 방지, 정면은 가까운 도로)
    for gx in np.arange(x0 + 40, x1 - 40, 16.0):
        for gy in np.arange(y0 + 40, y1 - 40, 16.0):
            cx, cy = gx + rnd.uniform(-3, 3), gy + rnd.uniform(-3, 3)
            if built_at(cx, cy) < 0.6 or ter.z(cx, cy) < 25.0 or is_ind(cx, cy):
                continue
            col = sat_rgb(cx, cy)
            if col[1] > col[0] * 1.06 and col[1] > col[2] and col.sum() < 1.2:
                continue
            d = np.hypot(roads.p[:, 0] - cx, roads.p[:, 1] - cy)
            i = int(d.argmin())
            if d[i] > 90:
                continue
            dx, dy = roads.p[i] - (cx, cy)
            rot = round((math.atan2(dy, dx) + math.pi / 2) / math.radians(15)) * math.radians(15)
            name = rnd.choice(HOUSES) if rnd.random() < 0.6 else rnd.choice(VILLAS[:3])
            lw, ld = LOTSZ[name.rsplit("_", 1)[1]]
            cells = lot_cells(cx, cy, rot, lw - 1, ld - 1)
            if cells is None or occ[cells].any():
                continue
            occ[cells] = True
            kind = "house" if name in HOUSES else "villa"
            add_asset(name, cx, cy, rot, kind)
            counts["fill_" + kind] = counts.get("fill_" + kind, 0) + 1

    # 4) 상세 구역 밖: 주거·공업 용지에 낮은 매스로 시가지 느낌 (전민·관평·대덕산단 원경)
    for e in area:
        t = e.get("tags", {})
        lu = t.get("landuse")
        if lu not in ("residential", "industrial", "commercial") or not e.get("geometry"):
            continue
        r = ring(e)
        if len(r) < 4:
            continue
        xs, ys = [p[0] for p in r], [p[1] for p in r]
        bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
        step = 70 if lu == "industrial" else 45
        for gx in np.arange(bx0 + step / 2, bx1, step):
            for gy in np.arange(by0 + step / 2, by1, step):
                if x0 < gx < x1 and y0 < gy < y1:
                    continue
                if not in_poly(gx, gy, r) or rnd.random() < 0.35:
                    continue
                jx, jy = gx + rnd.uniform(-8, 8), gy + rnd.uniform(-8, 8)
                if lu == "industrial":
                    places.append({"t": "box", "style": "shed", "x": jx, "y": jy, "w": rnd.uniform(30, 55), "d": rnd.uniform(18, 35),
                                   "h": rnd.uniform(7, 12), "rot": 0.0, "roof": [float(v) for v in sat_rgb(jx, jy)], "label": "원경 공장"})
                else:
                    places.append({"t": "box", "style": "far_res", "x": jx, "y": jy, "w": rnd.uniform(12, 22), "d": rnd.uniform(10, 16),
                                   "h": rnd.choice([7, 9, 11, 13]), "rot": 0.0, "roof": [float(v) for v in sat_rgb(jx, jy)], "label": "원경 주거"})
        counts["far_" + lu] = counts.get("far_" + lu, 0) + 1

    for p in places:
        if "z" not in p:
            # 매스는 윤곽 네 모서리 중 가장 낮은 지점에 (경사지에서 뜨지 않게)
            hw, hd = p["w"] / 2, p["d"] / 2
            c, s = math.cos(p["rot"]), math.sin(p["rot"])
            p["z"] = min(ter.z(p["x"] + u * c - v * s, p["y"] + u * s + v * c) for u in (-hw, hw) for v in (-hd, hd))
    # 라벨용 지점 (placeholder 랜드마크)
    marks = []
    tx_, ty_ = xy(36.4505, 127.4127)          # 한국타이어 대전공장 (Nominatim), 매스는 OSM 공장 윤곽 placeholder
    marks.append({"text": "한국타이어 대전공장 (placeholder)", "x": tx_, "y": ty_, "z": ter.z(tx_, ty_) + 30})
    for p in places:
        if p["t"] == "box" and p["style"] in ("station", "civic"):
            marks.append({"text": p["label"], "x": p["x"], "y": p["y"], "z": p["z"] + p["h"] + 5})
    json.dump({"near_box": NEAR, "places": places, "roads": road_lines, "marks": marks}, open(os.path.join(work, "placements.json"), "w", encoding="utf-8"),
              ensure_ascii=False)
    n_asset = sum(1 for p in places if p["t"] == "asset")
    print("placements:", len(places), "assets:", n_asset, "boxes:", len(places) - n_asset, counts)


if __name__ == "__main__":
    main()
