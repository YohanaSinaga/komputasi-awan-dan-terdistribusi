
"""
Tugas 13 - Aplikasi Setelah Audit Twelve-Factor App

Factor I   : Codebase dikelola melalui Git.
Factor II  : Dependencies dideklarasikan di requirements.txt.
Factor III : Konfigurasi menggunakan environment variable.
"""

import os
import requests

# Factor III: Config menggunakan environment variable
DATABASE_URL = os.getenv("DATABASE_URL")
PAYMENT_API_KEY = os.getenv("PAYMENT_API_KEY")

PAYMENT_API_URL = os.getenv(
    "PAYMENT_API_URL",
    "https://api.paymentgateway.example.com/v1/notify"
)

LOG_PATH = os.getenv("LOG_PATH", "logs/app.log")

def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Mengirim notifikasi pembayaran ke payment gateway."""

    if not PAYMENT_API_KEY:
        raise ValueError("PAYMENT_API_KEY belum diatur")

    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10
    )

    return response.status_code

def catat_log(pesan):
    """Mencatat aktivitas aplikasi."""

    # Membuat folder log jika belum tersedia
    os.makedirs(os.path.dirname(LOG_PATH) or ".", exist_ok=True)

    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(pesan + "\n")

if __name__ == "__main__":

    if not DATABASE_URL:
        raise ValueError("DATABASE_URL belum diatur")

    print("Konfigurasi database berhasil dibaca.")
    catat_log("Aplikasi dimulai")

    print("Aplikasi berhasil dijalankan.")