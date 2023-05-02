from speedyapi.loader import Endpoint
from speedyapi.server import _Handler


def test_handler_matches_simple_route(monkeypatch):
    endpoints = [Endpoint(method="GET", path="/ping", status=200, body={"ok": True})]
    _Handler.endpoints = endpoints

    class DummyRequest:
        command = "GET"
        path = "/ping"

    handler = _Handler.__new__(_Handler)  # type: ignore[call-arg]
    handler.command = "GET"
    handler.path = "/ping"

    match = handler._match()
    assert match is not None
    assert match.status == 200

