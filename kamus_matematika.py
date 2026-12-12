# Kamus istilah matematika menggunakan dictionary

kamus = {
    "bilangan prima": "Bilangan asli lebih dari 1 yang faktornya hanya 1 dan dirinya sendiri",
    "median": "Nilai tengah dari data yang sudah diurutkan",
    "modus": "Nilai yang paling sering muncul",
    "diameter": "Ruas garis melalui pusat lingkaran yang menghubungkan dua titik pada lingkaran",
    "variabel": "Simbol yang mewakili suatu nilai yang belum diketahui atau dapat berubah",
}


def tampilkan():
    print("\n=== Isi Kamus ===")
    for nomor, (istilah, arti) in enumerate(kamus.items(), start=1):
        print(f"{nomor}. {istilah.title()}: {arti}")


def minta_istilah(pesan):
    return input(pesan).strip().lower()


tampilkan()

# Menambah
istilah = minta_istilah("\nIstilah baru: ")
if istilah == "" or istilah in kamus:
    print("Istilah kosong atau sudah ada.")
else:
    kamus[istilah] = input("Artinya: ").strip()
    print("Istilah ditambahkan.")

# Mengubah
istilah = minta_istilah("\nIstilah yang diubah: ")
if istilah in kamus:
    kamus[istilah] = input("Arti baru: ").strip()
    print("Arti diperbarui.")
else:
    print("Istilah tidak ditemukan.")

# Menghapus
istilah = minta_istilah("\nIstilah yang dihapus: ")
if istilah in kamus:
    del kamus[istilah]
    print("Istilah dihapus.")
else:
    print("Istilah tidak ditemukan.")

# Mencari
istilah = minta_istilah("\nIstilah yang dicari: ")
print("Hasil:", kamus.get(istilah, "Istilah tidak ditemukan."))

tampilkan()
