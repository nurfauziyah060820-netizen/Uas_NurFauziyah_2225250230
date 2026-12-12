# Membaca nilai dari file CSV lalu menyimpan rekapnya ke file teks
import csv

nama_file = input("Nama file nilai (contoh: nilai.csv): ").strip()

try:
    with open(nama_file, newline="", encoding="utf-8") as f:
        baris_data = list(csv.DictReader(f))

    data = []
    for nomor, baris in enumerate(baris_data, start=2):
        try:
            nama = baris["nama"]
            nilai = float(baris["nilai"])
            if not 0 <= nilai <= 100:
                raise ValueError
            data.append((nama, nilai))
        except (ValueError, TypeError):
            print(f"Peringatan: baris {nomor} dilewati karena nilainya bukan angka 0-100.")

    if not data:
        print("Tidak ada data nilai yang bisa diolah.")
    else:
        angka = [nilai for _, nilai in data]
        with open("rekap.txt", "w", encoding="utf-8") as f:
            f.write("=== Rekap Nilai ===\n")
            for nama, nilai in data:
                status = "Lulus" if nilai >= 70 else "Remedial"
                f.write(f"{nama}: {nilai:g} ({status})\n")
            f.write(f"\nJumlah siswa : {len(data)}\n")
            f.write(f"Rata-rata    : {sum(angka) / len(angka):.2f}\n")
            f.write(f"Tertinggi    : {max(angka):g}\n")
            f.write(f"Terendah     : {min(angka):g}\n")
        print("Rekap berhasil disimpan ke rekap.txt")

except FileNotFoundError:
    print(f"Maaf, file '{nama_file}' tidak ditemukan. Periksa nama filenya.")
except KeyError:
    print("Maaf, file harus memiliki kolom 'nama' dan 'nilai'.")
except OSError:
    print("Maaf, file tidak bisa dibaca atau ditulis.")
