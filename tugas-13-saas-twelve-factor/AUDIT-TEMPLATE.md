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

## Factor II — Dependencies

**Temuan:** [dependency apa yang dipakai tapi tidak dideklarasikan/dikunci versinya?]

**Perbaikan:** [tunjukkan isi `requirements.txt` yang kalian buat, dengan versi terkunci]

## Factor III — Config

**Temuan 1:** [kredensial/endpoint apa yang hardcoded?]
**Perbaikan 1:** [bagaimana caranya lewat environment variable]

**Temuan 2:** [path lokal apa yang hardcoded?]
**Perbaikan 2:** [...]

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
