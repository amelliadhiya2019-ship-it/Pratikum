class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"{self.judul} - {self.penulis} ({self.tahun})"


# b. List yang berisi 5 objek buku
daftar_buku = [
    Buku("Pemrograman Python Dasar", "Andi Wijaya", 2022),
    Buku("Struktur Data dan Algoritma", "Rina Kusuma", 2021),
    Buku("Basis Data Relasional", "Andi Wijaya", 2023),
    Buku("Sistem Operasi Modern", "Budi Santoso", 2020),
    Buku("Pengantar Kecerdasan Buatan", "Siti Rahma", 2024),
]


# c. Fungsi untuk mencari buku berdasarkan penulis
def cari_buku_berdasarkan_penulis(kumpulan_buku, nama_penulis):
    hasil = []
    for buku in kumpulan_buku:
        if buku.penulis.lower() == nama_penulis.lower():
            hasil.append(buku)
    return hasil


# d. Tampilkan hasil pencarian
penulis_dicari = "Andi Wijaya"
hasil_pencarian = cari_buku_berdasarkan_penulis(daftar_buku, penulis_dicari)

print(f"=== Hasil Pencarian Buku oleh: {penulis_dicari} ===")
if hasil_pencarian:
    for buku in hasil_pencarian:
        print(buku.info())
else:
    print("Buku tidak ditemukan.")