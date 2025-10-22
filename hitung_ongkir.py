# Soal - Fungsi Ongkir RapidSend

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung ongkos kirim berdasarkan kota tujuan, berat, dan opsi asuransi.
    """
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 10000,
        "Surabaya": 10000
    }

    if kota not in tarif_dasar:
        return "Kota tidak tersedia"

    total = tarif_dasar[kota] + (2000 * berat_kg)
    
    if asuransi:
        total += 3000
    
    return total


# --- Contoh Pemanggilan ---
print(hitung_ongkir(5, "Jakarta"))            # Tanpa asuransi
print(hitung_ongkir(5, "Surabaya", True))     # Dengan asuransi
print(hitung_ongkir.__doc__)
