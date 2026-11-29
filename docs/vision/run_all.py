# -*- coding: utf-8 -*-
"""예상 전경 3장 재현: 배치 준비 → Blender 렌더 → 하단 문구.

사용: python docs/vision/run_all.py --data-root C:/Users/johye/Desktop/CitiesSimulator
      [--blender "C:/Program Files/Blender Foundation/Blender 5.2/blender.exe"] [--samples 96] [--only aerial]
--data-root 아래 maps/sintanjin_jeonmin/*.png, maps/.../_cache, cs2-import/ 를 읽기만 한다.
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = [
    # (이름, 출력 파일, 추가 인자, 부제)
    ("aerial", "sintanjin_jeonmin_예상전경_01_항공조감.png", [],
     "신탄진IC 동쪽 시작 타일 상공에서 북서쪽(톨게이트·신탄진 시가지·금강) — 로드맵 단기·중기·장기 완료 가정"),
    ("street", "sintanjin_jeonmin_예상전경_02_골목.png", ["--street-cam", "2781.5,4250,44.4,2780,4340,47.5,24"],
     "신탄진동 골목 눈높이 — 단독주택 01~04·빌라 A01~D01·근린상가 01 (실제 에셋)"),
    ("night", "sintanjin_jeonmin_예상전경_03_야경.png", [],
     "항공 조감 야경 — 창 실내등만 약하게, 간판·벽등 과발광 없음"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-root", required=True)
    ap.add_argument("--blender", default="C:/Program Files/Blender Foundation/Blender 5.2/blender.exe")
    ap.add_argument("--samples", default="96")
    ap.add_argument("--only")
    ap.add_argument("--skip-prep", action="store_true")
    a = ap.parse_args()
    work = os.path.join(HERE, "_work")
    if not a.skip_prep:
        subprocess.run([sys.executable, os.path.join(HERE, "prep_scene.py"), "--data-root", a.data_root], check=True)
    for shot, fname, extra, sub in SHOTS:
        if a.only and shot != a.only:
            continue
        raw = os.path.join(work, "raw_" + shot + ".png")
        # HIP GPU 는 야경(Emissive 텍스처 추가)에서 메모리 오류가 나서 CPU 로 통일
        subprocess.run([a.blender, "-b", "--factory-startup", "-P", os.path.join(HERE, "render_vision.py"), "--",
                        "--import-root", os.path.join(a.data_root, "cs2-import"), "--shot", shot,
                        "--samples", a.samples, "--cpu", "--out", raw] + extra, check=True)
        subprocess.run([sys.executable, os.path.join(HERE, "caption.py"), raw, os.path.join(HERE, fname), sub], check=True)


if __name__ == "__main__":
    main()
