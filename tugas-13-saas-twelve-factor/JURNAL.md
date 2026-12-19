# Jurnal Proses — Tugas 13 (YOHANNA PURNOMO)

## Proses audit

Kelompok melakukan pemeriksaan terhadap file bad_app.py berdasarkan tiga faktor Twelve-Factor App, yaitu Codebase, Dependencies, dan Config.

Pada pemeriksaan awal, kelompok menemukan beberapa masalah, seperti library requests yang belum dicantumkan dalam file dependency, kredensial database dan API key yang ditulis langsung di dalam kode, serta penggunaan path lokal developer.

Setelah dilakukan diskusi ulang, kelompok juga menemukan bahwa URL payment gateway termasuk konfigurasi yang sebaiknya dipindahkan ke environment variable.

- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang:

Pelanggaran yang ditemukan pertama kali adalah dependency yang belum dideklarasikan serta konfigurasi database dan API key yang masih hardcoded.

Setelah diskusi ulang, kelompok menemukan masalah tambahan berupa path log yang masih menggunakan lokasi khusus komputer developer dan endpoint payment gateway yang masih ditulis langsung di dalam fungsi.

## Proses perbaikan

Kelompok melakukan perbaikan dengan membuat requirements.txt untuk mencatat dependency yang digunakan aplikasi.

Selanjutnya, kelompok membuat fixed_app.py dengan memindahkan konfigurasi database, API key, endpoint payment gateway, dan path log ke environment variable.

Kelompok juga memastikan bahwa bad_app.py tetap dipertahankan tanpa perubahan sebagai bukti kondisi aplikasi sebelum dilakukan audit.

- Kendala saat membuat `fixed_app.py`: 

Kendala yang dihadapi adalah memahami penerapan setiap faktor Twelve-Factor App dan menyesuaikan kode agar konfigurasi dapat digunakan pada lingkungan yang berbeda.

Selain itu, kelompok perlu memastikan bahwa dependency sudah dideklarasikan dengan benar dan folder penyimpanan log dapat dibuat secara otomatis apabila belum tersedia.


KESIMPULAN :

Dari pengerjaan tugas ini, kelompok memahami pentingnya penerapan prinsip Twelve-Factor App dalam pengembangan aplikasi SaaS. Dengan pengelolaan codebase, dependency, dan konfigurasi yang tepat, aplikasi menjadi lebih mudah dipindahkan, dijalankan, dan dipelihara pada lingkungan yang berbeda.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
| ------- | ------- | --------------------- | ---------------------- | ------------------------------------------ |
| ...     | ...     | ...                   | ...                    | ...                                        |
