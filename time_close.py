from datetime import datetime, time, timedelta

# Waktu Close Market
def waktu_ke_close(pasar='forex'):

    # Daftar jam tutup harian (WIB)
    close_times = {
        'forex': time(5, 0),   # 05:00 WIB
        'crypto': time(7, 0),  # 07:00 WIB
    }

    # Ambil waktu sekarang dalam WIB
    now = datetime.now()

    # Ambil jam close sesuai pasar
    close_time = close_times.get(pasar.lower())
    if close_time is None:
        raise ValueError("Pasar tidak dikenal. Gunakan: 'forex', 'crypto', 'idx', atau 'nyse'.")

    # Gabungkan tanggal hari ini + jam close
    close_today = datetime.combine(now.date(), close_time)

    # Jika sudah lewat jam close, berarti close berikutnya besok
    if now >= close_today:
        close_today += timedelta(days=1)

    # Hitung selisih waktu
    delta = close_today - now
    jam = int(delta.total_seconds() // 3600)
    menit = int((delta.total_seconds() % 3600) // 60)

    return f"{jam} jam {menit} menit lagi menuju close harian ({pasar.upper()}) tanggal {datetime.now().strftime('%d-%m-%Y')}"

# --- Contoh penggunaan ---
print("Keterangan :")
print(waktu_ke_close('forex'))
print(waktu_ke_close('crypto'))