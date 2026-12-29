# Jurnal Proses — Tugas 12

## Platform PaaS dipilih(Yohanna Purnomo)

- Nama platform : PythonAnywhere (Free Beginner).
- Alasan: `Kelompok memilih PythonAnywhere karena menyediakan layanan hosting untuk aplikasi berbasis Python, termasuk Flask. Platform ini memiliki lingkungan Python yang sudah disediakan sehingga proses deployment lebih sederhana tanpa perlu mengelola sistem operasi dan infrastruktur server secara manual. Selain itu, tersedia paket gratis yang dapat digunakan untuk kebutuhan implementasi tugas.`

## Kendala saat deploy

- Error build/start yang ditemui dan cara mengatasinya:

Selama proses deployment, terdapat beberapa kendala yang ditemukan:

1. Permintaan informasi kartu pembayaran pada Render

Pada percobaan awal menggunakan Render, muncul permintaan untuk menambahkan informasi kartu pembayaran ketika akan melakukan deployment. Oleh karena itu, kelompok memilih menggunakan PythonAnywhere sebagai alternatif platform PaaS.

2. Ketidaksesuaian versi Python

Pada awalnya, virtual environment dibuat menggunakan Python 3.13, sedangkan konfigurasi Web App PythonAnywhere menggunakan Python 3.12. Hal ini menyebabkan ketidaksesuaian versi Python pada lingkungan aplikasi.

Cara mengatasi:

- Menghapus virtual environment yang sebelumnya dibuat.
- Membuat ulang virtual environment menggunakan Python 3.12.
- Mengaktifkan virtual environment yang baru.
- Menginstal kembali dependency menggunakan perintah pip install -r requirements.txt.

3. Konfigurasi WSGI

Aplikasi Flask perlu dihubungkan dengan konfigurasi WSGI agar dapat dijalankan oleh PythonAnywhere. Apabila konfigurasi tidak sesuai, platform tidak dapat mengimpor aplikasi dengan benar.

Cara mengatasi:

- Mengatur lokasi direktori aplikasi pada file WSGI.
- Menambahkan direktori aplikasi ke sys.path.
- Mengimpor objek Flask menggunakan from app import app as application.
- Menyimpan konfigurasi dan melakukan reload Web App.
  Setelah kendala tersebut berhasil diatasi, aplikasi dapat dijalankan secara online. Pengujian dilakukan dengan membuka halaman utama dan endpoint /health melalui browser. Keduanya berhasil memberikan respons sesuai dengan fungsi yang diharapkan.

## Link aplikasi aktif(Kholifa Ayu)

- platform: PythonAnywhere
- Halaman utama: https://yohanasinaga.pythonanywhere.com/
- Endpoint Health Check: https://yohanasinaga.pythonanywhere.com/health
- Respository Github: https://github.com/YohanaSinaga/komputasi-awan-dan-terdistribusi

Hasil :
Aplikasi Flask kelompok 9 berhasil dideploy dan dapat diakses melalui URL publik. Halaman utama menampilkan informasi kelompok dan waktu server. sedangkan endpoint/ health memberikan respons JSON dengan status ok.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
| ------- | ------- | --------------------- | ---------------------- | ------------------------------------------ |
| ...     | ...     | ...                   | ...                    | ...                                        |
