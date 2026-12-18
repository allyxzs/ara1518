
"""Local server, 127.0.0.1 only, no external calls."""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analyze, demo
from .web import PAGE

PORT = 15180


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # quiet
            pass

        def _send(self, code, body, ctype="application/json"):
            data = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/":
                self._send(200, PAGE, "text/html; charset=utf-8")
            elif self.path == "/api/health":
                self._send(200, json.dumps({"ok": True, "agente": "ara1518", "porta": PORT}))
            elif self.path == "/api/demo":
                self._send(200, json.dumps(demo(), ensure_ascii=False))
            else:
                self._send(404, json.dumps({"error": "not found"}))

        def do_POST(self):
            if self.path != "/api/build":
                self._send(404, json.dumps({"error": "not found"}))
                return
            try:
                length = int(self.headers.get("Content-Length") or 0)
                payload = json.loads(self.rfile.read(length) or b"{}")
                self._send(200, json.dumps(analyze(payload), ensure_ascii=False))
            except Exception as exc:  # validation / JSON errors -> 400
                self._send(400, json.dumps({"error": str(exc)}))

    return Handler


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), make_handler())


def serve():
    server = make_server()
    print(f"ARA 1518 at http://127.0.0.1:{PORT}")
    server.serve_forever()
