from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import List

from .loader import Endpoint


class _Handler(BaseHTTPRequestHandler):
    endpoints: List[Endpoint] = []

    def _match(self) -> Endpoint | None:
        method = self.command or "GET"
        path = self.path or "/"
        for ep in self.endpoints:
            if ep.method == method and ep.path == path:
                return ep
        return None

    def do_GET(self) -> None:  # noqa: N802
        self._handle()

    def do_POST(self) -> None:  # noqa: N802
        self._handle()

    def log_message(self, format: str, *args) -> None:  # noqa: A003
        # Tone down noisy logs a bit.
        if self.path == "/ping":
            return
        super().log_message(format, *args)

    def _handle(self) -> None:
        match = self._match()
        if not match:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"error":"not-found"}')
            return

        payload = json.dumps(match.body).encode("utf8")
        self.send_response(match.status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def run(endpoints: List[Endpoint], host: str = "127.0.0.1", port: int = 8080) -> None:
    """
    Run a minimal HTTP server using the given endpoint definitions.
    """
    _Handler.endpoints = list(endpoints)
    server = HTTPServer((host, port), _Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
