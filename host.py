#!/usr/bin/env python3
"""Serve Amine PS4 over a local network and set the AppCache MIME type."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

class AmineHandler(SimpleHTTPRequestHandler):
    def guess_type(self, path):
        if path.lower().endswith((".appcache", "cache.appcache")):
            return "text/cache-manifest"
        return super().guess_type(path)

    def end_headers(self):
        if self.path.split("?", 1)[0].endswith("cache.appcache"):
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

if __name__ == "__main__":
    address = ("0.0.0.0", 8080)
    print("Amine PS4 local host: http://<YOUR-PC-IP>:8080/")
    print("Keep this server running; open the URL once while online to cache files.")
    ThreadingHTTPServer(address, AmineHandler).serve_forever()
