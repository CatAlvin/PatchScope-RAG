"""Small configuration helpers used before a full settings layer is introduced."""

from __future__ import annotations

import os
from pathlib import Path


def project_root() -> Path:
    """Return the repository root when running from an editable installation."""
    return Path(__file__).resolve().parents[2]


def require_env(name: str) -> str:
    """Read a required environment variable without ever logging its value."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Required environment variable is missing: {name}")
    return value
