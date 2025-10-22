def jadwal_hari(hari):
    """
    Fungsi ini menerima input nama hari,
    lalu menampilkan jadwal kuliah untuk hari tersebut.
    Pencarian dilakukan dengan mengecek satu per satu isi list.
    """
    jadwal = [
        {"hari": "Senin", "mata_kuliah": "Algoritma"},
        {"hari": "Selasa", "mata_kuliah": "Basis Data"},
        {"hari": "Rabu", "mata_kuliah": "Pemrograman Python"},
        {"hari": "Kamis", "mata_kuliah": "Jaringan Komputer"},
        {"hari": "Jumat", "mata_kuliah": "Kewirausahaan"},
    ]

    for item in jadwal:
        if item["hari"].lower() == hari.lower():
            return f"Jadwal hari {hari}: {item['mata_kuliah']}"
    return f"Tidak ada jadwal pada hari {hari}"


# Contoh penggunaan
print(jadwal_hari("Senin"))
print(jadwal_hari("Kamis"))
print(jadwal_hari("Minggu"))
