
"""
Tugas 10 - Aplikasi sederhana untuk simulasi Load Balancing.
Mengembalikan ID instance-nya sendiri supaya distribusi beban bisa diamati.
"""

import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Mengambil ID instance dari environment variable
INSTANCE_ID = os.environ.get("INSTANCE_ID", "__BELUM_DI_SET__")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Simulasikan sedikit beban kerja
        time.sleep(0.05)

        # Mengirim response berisi ID instance
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        response = f"Ditangani oleh instance: {INSTANCE_ID}\n"
        self.wfile.write(response.encode("utf-8"))

    def log_message(self, format, *args):
        print(
            f"[{INSTANCE_ID}] {self.address_string()} - "
            f"{format % args}"
        )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))

    server = ThreadingHTTPServer(
        ("0.0.0.0", port),
        Handler
    )

    print(f"Instance {INSTANCE_ID} berjalan di port {port}")
    server.serve_forever()
