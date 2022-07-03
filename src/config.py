from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Settings:
    db_path: Path


def default_settings() -> Settings:
    return Settings(db_path=Path.home() / ".orbitindex.txt")

