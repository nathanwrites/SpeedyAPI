from pathlib import Path

from speedyapi.loader import load_endpoints


def test_load_endpoints_basic(tmp_path: Path) -> None:
    cfg = tmp_path / "api.yaml"
    cfg.write_text(
        "- method: GET\n"
        "  path: /ping\n"
        "  status: 201\n"
        "  body:\n"
        "    ok: true\n",
        encoding="utf8",
    )

    endpoints = load_endpoints(cfg)
    assert len(endpoints) == 1
    ep = endpoints[0]
    assert ep.method == "GET"
    assert ep.path == "/ping"
    assert ep.status == 201
    assert ep.body == {"ok": True}

