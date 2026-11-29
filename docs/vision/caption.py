# -*- coding: utf-8 -*-
"""렌더 결과에 하단 고지 문구와 위치 라벨을 넣는다 (Pillow).

사용: python docs/vision/caption.py <렌더.png> <출력.png> "<부제>"
<렌더.png>.labels.json 이 있으면 라벨(점 + 이름)을 그린다.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

FONT = "C:/Windows/Fonts/malgun.ttf"
FONT_B = "C:/Windows/Fonts/malgunbd.ttf"


def main(src, dst, subtitle):
    im = Image.open(src).convert("RGBA")
    W, H = im.size
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    f_lab = ImageFont.truetype(FONT_B, max(18, H // 50))
    lp = src + ".labels.json"
    if os.path.exists(lp):
        for lb in json.load(open(lp, encoding="utf-8")):
            x, y = lb["u"] * W, lb["v"] * H
            dr.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 214, 64, 255), outline=(20, 20, 20, 255), width=2)
            tx, ty = x + 12, (y - 38 if y > 60 else y + 14)   # 화면 위쪽 끝이면 점 아래로
            bb = dr.textbbox((tx, ty), lb["text"], font=f_lab)
            if bb[2] > W - 10:
                tx -= bb[2] - (W - 10)
                bb = dr.textbbox((tx, ty), lb["text"], font=f_lab)
            dr.line((x, y, tx, bb[3] + 4), fill=(255, 214, 64, 230), width=2)
            dr.rectangle((bb[0] - 8, bb[1] - 5, bb[2] + 8, bb[3] + 5), fill=(15, 18, 22, 200))
            dr.text((tx, ty), lb["text"], font=f_lab, fill=(255, 255, 255, 255))
    bar = max(64, H // 15)
    dr.rectangle((0, H - bar, W, H), fill=(10, 12, 16, 205))
    f1 = ImageFont.truetype(FONT_B, int(bar * 0.42))
    f2 = ImageFont.truetype(FONT, int(bar * 0.28))
    dr.text((28, H - bar + bar * 0.16), "예상 전경 · 실제 게임 화면 아님", font=f1, fill=(255, 220, 90, 255))
    t1w = dr.textlength("예상 전경 · 실제 게임 화면 아님", font=f1)
    dr.text((28 + t1w + 28, H - bar + bar * 0.30), subtitle, font=f2, fill=(230, 232, 236, 255))
    note = "Blender 렌더 · 지형 Copernicus DEM · 위성 Esri World Imagery · 도로·건물 윤곽 © OpenStreetMap"
    nw = dr.textlength(note, font=f2)
    if 28 + t1w + 28 + dr.textlength(subtitle, font=f2) + 40 + nw < W:
        dr.text((W - nw - 24, H - bar + bar * 0.30), note, font=f2, fill=(170, 175, 182, 255))
    Image.alpha_composite(im, ov).convert("RGB").save(dst, optimize=True)
    print("saved", dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
