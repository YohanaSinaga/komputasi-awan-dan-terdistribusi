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

**Perbaikan 1:** 

**Temuan 2:** 

**Perbaikan 2:** 

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
