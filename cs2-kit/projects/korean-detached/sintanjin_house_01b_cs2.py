# -*- coding: utf-8 -*-
"""신탄진 단독주택 01B (2x3, T2 변형: 적갈 벽돌 + 암회청 모임지붕 + 흰 슬래브·처마 띠 + 암회색 샷시)."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from detached_core import PRESETS, build_and_export

if __name__ == "__main__":
    build_and_export(PRESETS["01b"])
