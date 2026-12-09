class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"{self.nama} (Email: {self.email})"


# b. Dictionary yang menyimpan objek pelanggan dengan id sebagai key
daftar_pelanggan = {
    "PLG01": Pelanggan("PLG01", "Dina Lestari", "dina@example.com"),
    "PLG02": Pelanggan("PLG02", "Rizky Pratama", "rizky@example.com"),
    "PLG03": Pelanggan("PLG03", "Nadia Putri", "nadia@example.com"),
}


# c. Fungsi menambah, menghapus, dan mencari pelanggan
def tambah_pelanggan(data_pelanggan, id_pelanggan, nama, email):
    if id_pelanggan in data_pelanggan:
        print(f"ID {id_pelanggan} sudah terdaftar.")
    else:
        data_pelanggan[id_pelanggan] = Pelanggan(id_pelanggan, nama, email)
        print(f"Pelanggan {nama} ({id_pelanggan}) berhasil ditambahkan.")


def hapus_pelanggan(data_pelanggan, id_pelanggan):
    if id_pelanggan in data_pelanggan:
        dihapus = data_pelanggan.pop(id_pelanggan)
        print(f"Pelanggan {dihapus.nama} ({id_pelanggan}) berhasil dihapus.")
    else:
        print(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")

def cari_pelanggan(data_pelanggan, id_pelanggan):
    return data_pelanggan.get(id_pelanggan)


# d. Tampilkan seluruh daftar pelanggan
def tampilkan_semua_pelanggan(data_pelanggan):
    print("\n=== Daftar Pelanggan ===")
    if not data_pelanggan:
        print("Belum ada data pelanggan.")
        return
    for id_plg, pelanggan in data_pelanggan.items():
        print(f"{id_plg}: {pelanggan.info()}")

# Contoh penggunaan
tampilkan_semua_pelanggan(daftar_pelanggan)

print("\n=== Tambah & Hapus Pelanggan ===")
tambah_pelanggan(daftar_pelanggan, "PLG04", "Fajar Nugroho", "fajar@example.com")
hapus_pelanggan(daftar_pelanggan, "PLG02")

print("\n=== Cari Pelanggan ===")
id_dicari = "PLG04"
hasil_cari = cari_pelanggan(daftar_pelanggan, id_dicari)
if hasil_cari:
    print(f"Pelanggan ditemukan ({id_dicari}): {hasil_cari.info()}")
else:
    print(f"Pelanggan dengan ID {id_dicari} tidak ditemukan.")

tampilkan_semua_pelanggan(daftar_pelanggan)