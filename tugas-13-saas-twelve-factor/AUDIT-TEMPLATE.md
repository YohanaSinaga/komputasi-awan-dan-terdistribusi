# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:**

Yohanna Purnomo

Yohana Sinaga

Laura Chyndearni S

Kholifah Ayu

## Factor I — Codebase (YOHANNA PURNOMO)

**Temuan:**

Pada file `bad_app.py`, tidak ditemukan pelanggaran codebase secara langsung. Namun, penerapan Factor I perlu diperhatikan dalam pengelolaan repository.

Apabila aplikasi memiliki beberapa salinan kode yang berbeda untuk development dan production, hal tersebut dapat menyebabkan perbedaan versi dan kesulitan dalam pemeliharaan aplikasi.

**Perbaikan:**

- Menggunakan satu repository Git sebagai sumber kode utama.
- Menggunakan branch untuk mengelola proses pengembangan.
- Menggunakan codebase yang sama untuk development, testing, dan production.
- Tidak membuat salinan kode berbeda untuk setiap lingkungan deployment.

Kesimpulan :

Penerapan Factor I dilakukan dengan memastikan seluruh pengembangan aplikasi dikelola melalui satu repository Git sehingga kode lebih mudah dilacak, diperbarui, dan digunakan pada berbagai lingkungan deployment.

## Factor II — Dependencies (Yohana Sinaga)

**Temuan:** File `bad_app.py` menggunakan library `requests`, tetapi dependency tersebut tidak dicantumkan dalam file `requirements.txt`. Akibatnya, aplikasi berpotensi mengalami error ketika dijalankan di server yang belum memiliki library tersebut.

**Perbaikan:**  Membuat file `app/requirements.txt` untuk mendeklarasikan dependency beserta versi yang digunakan.

Isi `requirements.txt`:

```
requests==2.32.5
```

Dengan demikian, dependency dapat diinstal menggunakan perintah:

```
pip install -r app/requirements.txt
```

## Factor III — Config (Laura chyndearni)

**Temuan 1:**

Pada file bad_app.py terdapat konfigurasi DATABASE_URL dan PAYMENT_API_KEY yang ditulis langsung di dalam kode. Hal ini dapat menyebabkan kebocoran informasi rahasia dan menyulitkan perubahan konfigurasi pada lingkungan deployment yang berbeda.

**Perbaikan 1:**

Menggunakan environment variable dengan fungsi os.getenv() untuk mengambil konfigurasi database dan API key dari lingkungan sistem.

**Temuan 2:**

Terdapat LOG_PATH yang menggunakan lokasi lokal komputer developer, yaitu /Users/developer-a/foodgo/logs/app.log. Path tersebut belum tentu tersedia pada server lain.

**Perbaikan 2:**

Mengganti path lokal dengan environment variable LOG_PATH dan memberikan nilai default logs/app.log agar lokasi penyimpanan log lebih fleksibel.

**Temuan tambahan**

Endpoint payment gateway sebelumnya ditulis langsung di dalam fungsi kirim_notifikasi_pembayaran().

**Perbaikan:**

Memindahkan endpoint tersebut ke environment variable PAYMENT_API_URL sehingga dapat diubah tanpa mengedit source code.

## Ringkasan Perubahan di `fixed_app.py` (Kholifa Ayu)

1. menambahkan file requirements.txt untuk mencata dependency request dengan versi terkunci (factor II)
2. memindahkan konfigurasi database (DATABASE_URL) ke environment variable
3. Memindahkan API key (PAYMENT_API_KEY) dan endpoint payment gateway (PAYMENT_API_URL) ke environment variable.
4. Mengganti penggunaan path log lokal dengan konfigurasi LOG_PATH yang lebih fleksibel.
5. Menggunakan logging untuk mencatat aktivitas aplikasi.
