import http.server
import os
import posixpath
import socketserver
import threading
import webbrowser
from urllib.parse import unquote

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))
BLOCKED_TOP_LEVEL = {
    ".git",
    ".github",
    "server.py",
    "start.bat",
    "test.js",
    ".gitignore",
}


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def _is_blocked_path(self):
        rel = posixpath.normpath(unquote(self.path.split("?", 1)[0])).lstrip("/")
        if not rel or rel == ".":
            return False
        parts = [p for p in rel.split("/") if p]
        if any(part.startswith(".") for part in parts):
            return True
        return parts[0] in BLOCKED_TOP_LEVEL

    def do_GET(self):
        if self._is_blocked_path():
            self.send_error(404, "File not found")
            return
        super().do_GET()

    def do_HEAD(self):
        if self._is_blocked_path():
            self.send_error(404, "File not found")
            return
        super().do_HEAD()

    def list_directory(self, path):
        self.send_error(403, "Directory listing is disabled")
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("  UP Police - BNSS 126/135 Chalani Report Server")
    print(f"  Serving on: http://127.0.0.1:{PORT}")
    print("=" * 60)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        threading.Timer(0.4, lambda: webbrowser.open(f"http://127.0.0.1:{PORT}")).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
