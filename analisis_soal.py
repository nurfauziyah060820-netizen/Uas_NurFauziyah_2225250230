# Program analisis soal cerita matematika

KATA_KUNCI = {
    "Penjumlahan": ["jumlah", "total", "ditambah", "membeli lagi", "seluruhnya"],
    "Pengurangan": ["sisa", "diberikan", "dikurangi", "selisih"],
    "Perkalian": ["setiap", "masing-masing", "kali"],
    "Pembagian": ["dibagi", "dibagikan", "sama banyak"],
}

soal = input("Masukkan soal cerita: ").strip()

if len(soal) == 0:
    print("Soal tidak boleh kosong.")
else:
    kecil = soal.lower()
    kata = soal.split()

    # Ambil angka bulat dari setiap kata
    angka = []
    for k in kata:
        bersih = k.strip(".,?!:;()")
        if bersih.isdigit():
            angka.append(int(bersih))

    # Cari operasi yang mungkin berdasarkan kata kunci
    operasi = []
    for nama, daftar in KATA_KUNCI.items():
        for kunci in daftar:
            if kecil.find(kunci) != -1:
                operasi.append(nama)
                break

    print("\n=== Hasil Analisis ===")
    print("Jumlah karakter :", len(soal))
    print("Jumlah kata     :", len(kata))
    print("Banyak angka    :", len(angka))
    print("Daftar angka    :", angka)
    print("Kalimat tanya   :", "Ya" if soal.endswith("?") else "Tidak")
    print("Dugaan operasi  :", ", ".join(operasi) if operasi else "Tidak diketahui")
    print("Huruf kapital   :", soal.upper())
    print("Cuplikan soal   :", soal[:30] + "...")
