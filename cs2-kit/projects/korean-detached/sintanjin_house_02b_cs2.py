# -*- coding: utf-8 -*-
"""신탄진 단독주택 02B (2x2, T1 변형: 회백 미장 스타코 + 암회청 모임지붕 + 콘크리트 미장 담장·철제 대문)."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from detached_core import PRESETS, build_and_export

if __name__ == "__main__":
    build_and_export(PRESETS["02b"])
