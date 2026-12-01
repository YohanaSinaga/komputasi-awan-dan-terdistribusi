# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance(Yohana Sinaga)

- Kendala saat konfigurasi upstream: ...

Implementasi dilakukan menggunakan Docker Compose untuk menjalankan beberapa instance aplikasi Python dan Nginx sebagai load balancer. Nginx menggunakan konfigurasi upstream untuk meneruskan request ke instance aplikasi yang tersedia.

Aplikasi menggunakan environment variable `<span>INSTANCE_ID</span>` agar setiap response dapat menunjukkan instance yang menangani request. Pengujian awal menggunakan tiga instance, yaitu app1, app2, dan app3. Selanjutnya dilakukan penambahan instance app4 untuk simulasi horizontal scaling.

Kendala yang ditemui selama proses adalah Docker Engine sempat tidak dapat diakses ketika daemon Docker Desktop belum berjalan. Setelah Docker Desktop aktif, container dapat dijalankan dan pengujian dapat dilanjutkan. Selain itu, konfigurasi Nginx dan Docker Compose disesuaikan untuk skenario tiga instance, empat instance, dan vertical scaling.

## Hasil Load Test Horizontal (3 instance)

- Distribusi request per instance: ...

Load test dilakukan dengan 300 request dan concurrency 30 melalui Nginx pada port 8080.

Hasil pengujian:

* Total request: 300
* Request berhasil: 300
* Request gagal: 0
* app1: 100 request
* app2: 100 request
* app3: 100 request
* Waktu total: 1.47 detik
* Average latency: 86.62 ms
* Median latency: 62.22 ms
* P95 latency: 97.92 ms
* Throughput: 204.02 request/detik

Hasil menunjukkan bahwa Nginx berhasil mendistribusikan 300 request secara merata kepada tiga instance aplikasi. Seluruh request berhasil diproses tanpa kegagalan.

## Hasil Setelah Scale-up (4 instance) (Kholifa)

- Distribusi request per instance: ...

Simulasi horizontal scaling dilakukan dengan menambahkan app4 sehingga terdapat empat instance aplikasi di belakang Nginx. Pengujian kembali dilakukan dengan 300 request dan concurrency 30.

hasil pengujian:
* total request: 300
* Request berhasil: 300
* Request gagal: 0
* app1: 75 request
* app2: 75 request
* app3: 75 request
* app4: 75 request
* waktu total: 1.31 detik
* average latency: 75.58 ms
* median latency: 57.47 ms
* P95 latency: 102.53 ms
Throughput: 229.86 request/detik

Penambahan satu instance menyebabkan distribusi request terbagi rata ke empat instance. Average latency mengalami penurunan dan throughput mengalami peningkatan dibandingkan konfigurasi tiga instance. Namun, P95 latency sedikit meningkat, sehingga penambahan instance tidak selalu membuat seluruh ukuran latency menurun.

## Hasil Vertical Scaling (1 instance besar)

- Latensi/kegagalan dibanding horizontal: ...

Pada simulasi vertical scaling, aplikasi dijalankan menggunakan satu instance dengan alokasi resource lebih besar, yaitu 2 CPU dan memori 1 GB, melalui konfigurasi Docker Compose.

Berdasarkan bukti pengujian, request berhasil dilayani oleh instance app1. Pada skenario ini tidak terjadi distribusi request antar-instance karena hanya satu instance aplikasi yang digunakan.

Pengujian vertical scaling ini menunjukkan perbedaan pendekatan dengan horizontal scaling. Vertical scaling meningkatkan resource pada satu instance, sedangkan horizontal scaling menambah jumlah instance aplikasi. Perbandingan performa numerik secara langsung dengan hasil benchmark horizontal belum dapat disimpulkan karena bukti benchmark kuantitatif vertical scaling belum tersedia.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
| ------- | ------- | --------------------- | ---------------------- | ------------------------------------------ |
| ...     | ...     | ...                   | ...                    | ...                                        |
