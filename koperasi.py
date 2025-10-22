# Soal 2 - Input Sederhana & If-Else
# Studi Kasus: Koperasi mencatat 3 setoran mingguan

# 1) Meminta tiga angka satu per satu
setoran1 = int(input("Masukkan setoran minggu 1: "))
setoran2 = int(input("Masukkan setoran minggu 2: "))
setoran3 = int(input("Masukkan setoran minggu 3: "))

# 4) Validasi input
if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Input tidak valid")
else:
    # 2) Menjumlahkan semuanya
    total = setoran1 + setoran2 + setoran3
    print(f"Total setoran: {total}")

    # 3) Kategorisasi dengan if-else
    if total < 300000:
        print("Kategori: Rendah")
    elif total < 600000:
        print("Kategori: Sedang")
    else:
        print("Kategori: Tinggi")
