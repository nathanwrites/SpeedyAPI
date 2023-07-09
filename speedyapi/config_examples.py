from __future__ import annotations

from pathlib import Path


def find_examples_root(start: str | None = None) -> Path:
    """
    Best-effort helper to locate the examples directory when running from source.
    """
    base = Path(start or __file__).resolve().parent.parent
    return base / "examples"


def list_example_files() -> list[Path]:
    root = find_examples_root()
    if not root.exists():
        return []
    return sorted(p for p in root.glob("*.yaml") if p.is_file())

