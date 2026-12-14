"""Test helper that imports the script without requiring package installation."""

from __future__ import annotations

import importlib.util
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "analysis" / "agreement.py"
SPEC = importlib.util.spec_from_file_location("agreement", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"Unable to load {MODULE_PATH}")
agreement = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(agreement)
