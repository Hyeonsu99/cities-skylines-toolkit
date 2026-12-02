# -*- coding: utf-8 -*-
"""신탄진 단독주택 03B (2x2, T3 변형: 적갈 벽돌 + 회백 스타코 외부계단 + 평지붕 파라펫·우레탄 + 벽돌 담장)."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from detached_core import PRESETS, build_and_export

if __name__ == "__main__":
    build_and_export(PRESETS["03b"])
