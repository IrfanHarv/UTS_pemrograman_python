import os
import csv
import json
import logging

# --- 1) Setup folder dan logging ---
os.makedirs("data", exist_ok=True)
logging.basicConfig(
    filename="data/log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Mulai proses rekap presensi...")

try:
    # --- 2) Tulis CSV ---
    csv_path = "data/presensi.csv"
    with open(csv_path, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["nim", "nama", "hadir_uts"])
        writer.writerow(["230103167", "Irfan", 1])
        writer.writerow(["230103168", "Gigieh", 0])
        writer.writerow(["230103169", "Rina", 1])
    logging.info("File CSV berhasil ditulis.")

    # --- 3) Baca kembali CSV dan hitung total ---
    total = hadir = 0
    with open(csv_path, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total += 1
            if row["hadir_uts"] == "1":
                hadir += 1

    persentase = (hadir / total) * 100

    ringkasan = {
        "total_mahasiswa": total,
        "hadir": hadir,
        "persentase": f"{persentase:.2f}%"
    }

    # Simpan ke JSON
    json_path = "data/ringkasan.json"
    with open(json_path, mode="w") as file:
        json.dump(ringkasan, file, indent=4)

    logging.info("Ringkasan berhasil disimpan ke JSON.")

except Exception as e:
    logging.error(f"Gagal memproses file: {e}")
    print("Terjadi kesalahan saat memproses data!")

else:
    print("Rekap presensi selesai, data tersimpan di folder 'data'.")
