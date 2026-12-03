# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi (Laura chyndearni)

- *Skenario dipilih:* Backup Otomatis Terjadwal menggunakan Cron dan Rsync.
- *Alasan:* Backup dipilih karena perusahaan perlu menjaga keamanan data dan mengurangi risiko kehilangan file penting. Cron digunakan untuk menjadwalkan backup, sedangkan Rsync digunakan untuk menyalin file secara otomatis.

## Kendala saat build/run

- Pada percobaan awal terjadi error exec format error saat menjalankan provision.sh. Kendala diperbaiki dengan mengubah format file ke Unix (LF) dan menyesuaikan ENTRYPOINT agar script dijalankan melalui Bash.
- Setelah diperbaiki, Docker image berhasil dibangun dan container berhasil dijalankan.
- Sempat terjadi kesalahan saat memeriksa folder backup karena terminal berada di direktori yang tidak sesuai. Hal ini diselesaikan dengan berpindah ke direktori proyek.

## Bukti otomasi berjalan (Kholifa)

- Container berhasil menjalankan provisioning dan melakukan backup pertama secara otomatis.
- Cron berhasil menjalankan backup setiap satu menit.
- File database.sql, dokumen.txt, dan laporan.txt berhasil disalin ke folder data/backups.
- Bukti berupa screenshot build Docker, container berjalan, hasil backup, dan log Cron tersedia di folder bukti/.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
| ------- | ------- | --------------------- | ---------------------- | ------------------------------------------ |
| ...     | ...     | ...                   | ...                    | ...                                        |
