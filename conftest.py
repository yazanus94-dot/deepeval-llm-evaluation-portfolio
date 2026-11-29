"""Pytest path setup for the support-RAG evaluation portfolio."""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
for _path in (PROJECT_ROOT, PROJECT_ROOT / "src"):
    _str = str(_path)
    if _str not in sys.path:
        sys.path.insert(0, _str)
