#!/usr/bin/env python3
"""Serve the Amine PS4 host over HTTPS on the local network."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from ssl import SSLContext, PROTOCOL_TLS_SERVER
import os
import socket
import sys

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
PORT = int(os.environ.get("AMINE_PORT", "443"))
CERT = ROOT / "localhost.pem"

class Handler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".appcache": "text/cache-manifest",
        ".bin": "application/octet-stream",
        ".elf": "application/octet-stream",
    }
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

def lan_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("192.0.2.1", 80))
        return sock.getsockname()[0]
    except OSError:
        return "YOUR-PC-IP"
    finally:
        sock.close()

def main():
    if not CERT.is_file():
        raise SystemExit("ERROR: localhost.pem is missing from the project folder.")
    context = SSLContext(PROTOCOL_TLS_SERVER)
    context.load_cert_chain(str(CERT))
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    server.socket = context.wrap_socket(server.socket, server_side=True)
    ip = lan_ip()
    print("\\nAMINE PS4 LOCAL HOST")
    print(f"Serving folder: {ROOT}")
    print(f"Open on the PS4 (same Wi-Fi/LAN): https://{ip}:{PORT}/")
    print("Keep this window open. Internet access is not required.")
    print("If port 443 is busy or permission is denied, run with AMINE_PORT=8443.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nStopping local host...")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
