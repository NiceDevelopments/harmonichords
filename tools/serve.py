"""Lokale Vorschau wie auf GitHub Pages (Pfadpraefix /harmonichords): python -I tools/serve.py [port]
Dann http://localhost:8765/harmonichords/ oeffnen."""
import functools, http.server, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PREFIX = "/harmonichords"


class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith(PREFIX):
            path = path[len(PREFIX):] or "/"
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


import os
port = int(os.environ.get("PORT") or (sys.argv[1] if len(sys.argv) > 1 else 8765))
http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(H, directory=str(ROOT))).serve_forever()
