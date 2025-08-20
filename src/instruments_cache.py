"""Utilities for caching instrument metadata locally."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

CACHE_FILE = Path("instruments.json")


def load_cache() -> Dict[str, Any]:
    """Load the instrument cache from :data:`CACHE_FILE` if it exists."""
    if CACHE_FILE.exists():
        with open(CACHE_FILE, "r", encoding="utf-8") as fh:
            return json.load(fh)
    return {}


def save_cache(data: Dict[str, Any]) -> None:
    """Persist *data* to :data:`CACHE_FILE`.

    The directory is created automatically if required.
    """
    CACHE_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
