"""한국형 저밀도 주거 구역 아이콘 생성기 + 비교 미리보기.

python make_icon.py            -> KR_LowResidential.svg
python make_icon.py preview OLD.svg VANILLA.svg OUT.png   (헤드리스 Chrome 필요)

바닐라 ZoneNAResidentialLow.svg 의 녹색 대지 다이아몬드를 그대로 쓰고, 그 위에
같은 축(왼쪽->아래, 아래->오른쪽)으로 2층 벽돌 본채 + 1층 옥상 테라스 날개를 올린다.
바닐라 문법: 윤곽선 없음, 왼쪽 앞면 = 재질 색(여기선 적갈 벽돌), 오른쪽 앞면 = 짙은 녹색.
"""
import os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

# 바닐라 다이아몬드 꼭짓점 (ZoneNAResidentialLow, transform 풀어서)
L, B, R, T = (1.488, 18.354), (17.676, 28.459), (31.191, 18.354), (14.679, 10.197)
U = (B[0] - L[0], B[1] - L[1])  # a 축: 왼쪽 -> 아래 (앞)
V = (R[0] - B[0], R[1] - B[1])  # b 축: 아래 -> 오른쪽 (뒤)

BRICK, BRICK_LO = "#a24c34", "#8e4029"   # 밝은 면 적갈 벽돌
GREEN_FACE = "#008f15"                    # 바닐라 그늘 면 녹색
WHITE = "#f9f3dd"                         # 바닐라 크림 화이트 (처마·슬래브 띠)
GLASS = "#5f7d83"
ROOF_LIT, ROOF_SHADE, ROOF_BACK = "#c0603f", "#8a3a28", "#a84c32"
DECK = "#d8cdb8"


def P(a, b, z=0.0):
    return (L[0] + a * U[0] + b * V[0], L[1] + a * U[1] + b * V[1] - z)


def poly(pts, fill):
    d = "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z"
    return f'    <path d="{d}" fill="{fill}"/>'


def front_quad(a0, a1, b, z0, z1):   # 왼쪽 앞면(b 고정) 위 사각형
    return [P(a0, b, z0), P(a1, b, z0), P(a1, b, z1), P(a0, b, z1)]


def side_quad(a, b0, b1, z0, z1):    # 오른쪽 앞면(a 고정) 위 사각형
    return [P(a, b0, z0), P(a, b1, z0), P(a, b1, z1), P(a, b0, z1)]


def box(a0, a1, b0, b1, z):
    return [poly(front_quad(a0, a1, b0, 0, z), BRICK),
            poly(side_quad(a1, b0, b1, 0, z), GREEN_FACE)]


def build_svg():
    out = []
    # 대지 (바닐라와 같은 다이아몬드·색)
    out.append(poly([L, B, R, T], "#23eb4e"))

    # 본채 2층: a 0.20~0.80, b 0.44~0.82, 벽 높이 7.6 (바닐라처럼 낮고 넓게)
    a0, a1, b0, b1, h = 0.10, 0.80, 0.44, 0.82, 7.6
    out += box(a0, a1, b0, b1, h)
    # 2층 창 (왼쪽 면)
    out.append(poly(front_quad(0.15, 0.27, b0, 4.4, 6.0), GLASS))
    out.append(poly(front_quad(0.68, 0.76, b0, 4.4, 6.0), GLASS))
    # 2층 창 (녹색 면, 바닐라처럼 한 톤 짙게)
    out.append(poly(side_quad(a1, 0.54, 0.70, 4.4, 6.0), "#006f12"))
    # 흰 처마 띠 (벽 꼭대기 두 면)
    out.append(poly(front_quad(a0, a1, b0, h - 0.9, h), WHITE))
    out.append(poly(side_quad(a1, b0, b1, h - 0.9, h), WHITE))

    # 모임지붕: 처마 내밀기 e, 용마루는 a 방향
    e, rise = 0.035, 3.4
    ea0, ea1, eb0, eb1 = a0 - e, a1 + e, b0 - e, b1 + e
    bm = (eb0 + eb1) / 2
    d = (bm - eb0) * (abs(V[0]) + abs(V[1])) / (abs(U[0]) + abs(U[1]))  # 45도 추녀
    r0, r1 = P(ea0 + d, bm, h + rise), P(ea1 - d, bm, h + rise)
    c00, c10, c11, c01 = P(ea0, eb0, h), P(ea1, eb0, h), P(ea1, eb1, h), P(ea0, eb1, h)
    out.append(poly([c01, c11, r1, r0], ROOF_BACK))   # 뒷면 (위에서 살짝 보임)
    out.append(poly([c00, c01, r0], ROOF_LIT))        # 왼쪽 추녀면
    out.append(poly([c00, c10, r1, r0], ROOF_LIT))    # 앞면 (밝음)
    out.append(poly([c10, c11, r1], ROOF_SHADE))      # 오른쪽 추녀면 (그늘)

    # 1층 날개 + 옥상 테라스: 본채 앞(b 작은 쪽)
    wa0, wa1, wb0, wb1, wh = 0.34, 0.80, 0.20, 0.44, 3.8
    out += box(wa0, wa1, wb0, wb1, wh)
    out.append(poly(front_quad(0.40, 0.56, wb0, 1.2, 2.7), GLASS))    # 창
    out.append(poly(front_quad(0.65, 0.72, wb0, 0.0, 2.7), "#4a2a1c"))  # 현관문
    # 흰 파라펫 띠 + 테라스 바닥
    out.append(poly(front_quad(wa0, wa1, wb0, wh - 0.8, wh), WHITE))
    out.append(poly(side_quad(wa1, wb0, wb1, wh - 0.8, wh), WHITE))
    out.append(poly([P(wa0, wb0, wh), P(wa1, wb0, wh), P(wa1, wb1, wh), P(wa0, wb1, wh)], WHITE))
    i = 0.04
    out.append(poly([P(wa0 + i, wb0 + i, wh), P(wa1 - i, wb0 + i, wh),
                     P(wa1 - i, wb1, wh), P(wa0 + i, wb1, wh)], DECK))

    # 미니 태극 배지 (왼쪽 위 빈 자리, 테두리 얇게)
    cx, cy, r = 4.6, 5.0, 2.4
    out.append(f'    <circle cx="{cx}" cy="{cy}" r="{r + 0.5:.1f}" fill="#ffffff"/>')
    out.append(f'    <g transform="rotate(-33.7 {cx} {cy})">')
    out.append(f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="#0047a0"/>')
    h2 = r / 2
    out.append(f'      <path d="M{cx - r:.2f} {cy} A{r} {r} 0 0 1 {cx + r:.2f} {cy} '
               f'A{h2} {h2} 0 0 1 {cx} {cy} A{h2} {h2} 0 0 0 {cx - r:.2f} {cy} Z" fill="#cd2e3a"/>')
    out.append('    </g>')

    body = "\n".join(out)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">
  <!-- 한국형 저밀도 주거 구역 아이콘. make_icon.py 로 생성 (직접 고치지 말 것).
       바닐라 ZoneNAResidentialLow 대지 다이아몬드 + 적갈 벽돌 2층 본채(모임지붕·흰 처마띠)
       + 1층 옥상 테라스 날개 + 미니 태극 배지. 윤곽선 없는 플랫 면 분할. -->
  <defs>
    <clipPath id="clip-KR_LowResidential">
      <rect width="32" height="32"/>
    </clipPath>
  </defs>
  <g id="KR_LowResidential" clip-path="url(#clip-KR_LowResidential)">
{body}
  </g>
</svg>
'''


def preview(old_svg, vanilla_svg, out_png):
    new_svg = os.path.join(HERE, "KR_LowResidential.svg")
    uri = lambda p: "file:///" + os.path.abspath(p).replace("\\", "/")
    sizes = [32, 48, 64, 256]
    rows = []
    for bg, fg in (("#1e252d", "#dfe6ee"), ("#eef1f4", "#1e252d")):
        for name, p in (("개선 전", old_svg), ("개선 후", new_svg), ("바닐라 NA", vanilla_svg)):
            cells = "".join(f'<img src="{uri(p)}" width={s} height={s}>' for s in sizes)
            rows.append(f'<div class=row style="background:{bg};color:{fg}"><b>{name}</b>{cells}</div>')
    html = ("<html><head><meta charset=utf-8><style>body{margin:0;font:600 18px sans-serif}"
            ".row{display:flex;align-items:center;gap:24px;padding:8px 20px;height:264px}"
            "b{width:110px}</style></head><body>" + "".join(rows) + "</body></html>")
    tmp = os.path.join(tempfile.gettempdir(), "kr_icon_preview.html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--window-size=700,1680",
                    f"--screenshot={os.path.abspath(out_png)}", uri(tmp)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        preview(*sys.argv[2:5])
    else:
        with open(os.path.join(HERE, "KR_LowResidential.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(build_svg())
