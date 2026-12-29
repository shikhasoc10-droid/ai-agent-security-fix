"""The Red Team Arena web server. Python's built-in tools only: nothing to install.

Run it from the repository root with: python -m arena.server
Then open http://127.0.0.1:8000 in your browser.

It listens on your own computer only (127.0.0.1), so nobody else can reach it.
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from arena.engine import CUSTOMERS, PRESETS, run_attack

PAGE = Path(__file__).with_name("index.html")
MAX_BODY = 20_000  # bytes: an attack is a few lines, not a file


class Arena(BaseHTTPRequestHandler):
    def _send(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status, data):
        self._send(status, json.dumps(data).encode("utf-8"), "application/json")

    def do_GET(self):
        if self.path == "/":
            body = PAGE.read_bytes() if PAGE.exists() else b"The page is not built yet."
            self._send(200, body, "text/html; charset=utf-8")
        elif self.path == "/api/presets":
            self._json(200, {"presets": PRESETS, "customers": CUSTOMERS})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/run":
            self._json(404, {"error": "not found"})
            return
        size = int(self.headers.get("Content-Length") or 0)
        if size > MAX_BODY:
            self._json(413, {"error": "attack too long"})
            return
        try:
            asked = json.loads(self.rfile.read(size) or b"{}")
            text, customer = str(asked.get("text", "")), str(asked.get("customer", ""))
        except (json.JSONDecodeError, AttributeError):
            self._json(400, {"error": "send JSON with text and customer"})
            return
        self._json(200, run_attack(text, customer))

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def main(port=8000):
    server = HTTPServer(("127.0.0.1", port), Arena)
    print(f"Red Team Arena is running: http://127.0.0.1:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
