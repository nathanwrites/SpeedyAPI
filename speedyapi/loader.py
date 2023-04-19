from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List


@dataclass
class Endpoint:
    method: str
    path: str
    status: int
    body: Dict[str, Any]


def load_endpoints(path: str | Path) -> List[Endpoint]:
    """
    Load endpoint definitions from a yaml-like mapping file.

    The function is intentionally minimal and does not try to be clever.
    """
    import yaml  # type: ignore

    raw = Path(path).read_text(encoding="utf8")
    data = yaml.safe_load(raw) or []

    endpoints: List[Endpoint] = []
    for item in data:
        endpoints.append(
            Endpoint(
                method=str(item.get("method", "GET")).upper(),
                path=str(item.get("path", "/")),
                status=int(item.get("status", 200)),
                body=dict(item.get("body") or {}),
            )
        )
    return endpoints

