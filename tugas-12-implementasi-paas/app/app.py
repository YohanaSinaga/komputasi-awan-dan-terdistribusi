"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Kelompok 9"

@app.route("/")
def index():
    waktu_server = datetime.datetime.now()

    return f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Tugas 12 - Implementasi PaaS</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f3f4f6;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }}

            .container {{
                background: white;
                padding: 40px;
                border-radius: 12px;
                text-align: center;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                max-width: 500px;
                width: 85%;
            }}

            h1 {{
                color: #2563eb;
            }}

            p {{
                color: #374151;
                line-height: 1.6;
            }}

            .status {{
                color: #16a34a;
                font-weight: bold;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Implementasi PaaS</h1>
            <p><strong>Nama Kelompok:</strong> {NAMA_KELOMPOK}</p>
            <p><strong>Waktu Server:</strong> {waktu_server.strftime("%Y-%m-%d %H:%M:%S")}</p>
            <p class="status">Aplikasi berhasil dijalankan!</p>
            <p>Platform as a Service (PaaS)</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    waktu_server = datetime.datetime.now()

    return jsonify({
        "status": "ok",
        "timestamp": waktu_server.isoformat(timespec="seconds")
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)