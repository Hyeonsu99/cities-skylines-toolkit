# -*- coding: utf-8 -*-
"""신탄진 단독주택 01C (2x3, T2 변형: 흑회 벽돌 + 2층 평지붕 흰 파라펫·우레탄 옥상 + 옥상 테라스 + 흰 PVC 창틀)."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from detached_core import PRESETS, build_and_export

if __name__ == "__main__":
    build_and_export(PRESETS["01c"])
