"""Local HTTP server, 127.0.0.1 only, stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo_result
from .web import PAGE

PORT = 15020


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        raw = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1502", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo_result(), ensure_ascii=False))
        else:
            self._send(404, json.dumps({"ok": False, "error": "not found"}))

    def do_POST(self):
        if self.path != "/api/deadline":
            self._send(404, json.dumps({"ok": False, "error": "not found"}))
            return
        try:
            length = min(int(self.headers.get("Content-Length") or 0), 1_000_000)
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, json.dumps(analyze(data), ensure_ascii=False))
        except Exception as e:  # noqa: BLE001 - report as 400 JSON
            self._send(400, json.dumps({"ok": False, "error": str(e)}))

    def log_message(self, *args):
        pass


def serve(port=PORT):
    print(f"ARA 1502 at http://127.0.0.1:{port}/ (local only)")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
