
#!/bin/bash

# ==========================================
# TUGAS 11 - IMPLEMENTASI IAAS
# SKENARIO 1: BACKUP OTOMATIS TERJADWAL
# ==========================================
#
# Tujuan:
# Melakukan pencadangan data perusahaan secara otomatis.
#
# Tools:
# - Cron  : Menjadwalkan proses backup.
# - Rsync : Menyalin data ke folder backup.
#
# Alur:
# /data/source -> Rsync -> /data/backups
#
# Backup pertama dilakukan ketika container menyala.
# Backup berikutnya dijalankan otomatis oleh Cron.
# ==========================================

set -euo pipefail

# Konfigurasi direktori
SOURCE_DIR="/data/source"
BACKUP_DIR="/data/backups"
LOG_FILE="/opt/provision/provision.log"
CRON_LOG="/var/log/backup-cron.log"

# Fungsi untuk mencatat aktivitas
log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

# ==========================================
# FUNGSI BACKUP
# ==========================================

perform_backup() {

    # Membuat nama folder berdasarkan waktu
    BACKUP_NAME="backup-$(date '+%Y%m%d-%H%M%S')"
    DEST_DIR="$BACKUP_DIR/$BACKUP_NAME"

    # Membuat direktori jika belum tersedia
    mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

    # Memeriksa apakah folder sumber kosong
    if [ -z "$(ls -A "$SOURCE_DIR")" ]; then
        log "PERINGATAN: Folder sumber kosong. Backup dilewati."
        return 0
    fi

    # Membuat folder tujuan backup
    mkdir -p "$DEST_DIR"

    # Menyalin data menggunakan Rsync
    rsync -a "$SOURCE_DIR/" "$DEST_DIR/"

    log "Backup berhasil disimpan di $DEST_DIR"
}

# ==========================================
# EKSEKUSI BACKUP OLEH CRON
# ==========================================

# Jika script dipanggil dengan parameter --backup,
# jalankan backup saja tanpa mengaktifkan Cron kembali.
if [[ "${1:-}" == "--backup" ]]; then
    perform_backup
    exit 0
fi

# ==========================================
# PROSES PROVISIONING SAAT STARTUP
# ==========================================

log "Provisioning dimulai - simulasi VM Linux menyala"

# Membuat direktori sumber dan backup
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

# Membuat file log Cron
touch "$CRON_LOG"

log "Direktori sumber dan backup berhasil disiapkan"

# Melakukan backup pertama saat container menyala
log "Menjalankan backup pertama..."
perform_backup

# ==========================================
# KONFIGURASI JADWAL CRON
# ==========================================

cat > /etc/cron.d/auto-backup <<EOF
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

* * * * * root /bin/bash /opt/provision/provision.sh --backup >> /var/log/backup-cron.log 2>&1
EOF

# Mengatur permission file Cron
chmod 0644 /etc/cron.d/auto-backup

# Mengaktifkan service Cron
cron

log "Cron berhasil diaktifkan"
log "Backup otomatis dijadwalkan setiap 1 menit"
log "Provisioning selesai"

# Menjaga container tetap berjalan
tail -F "$LOG_FILE" "$CRON_LOG"
