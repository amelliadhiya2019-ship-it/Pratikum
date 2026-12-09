class Mahasiswa:
    universitas = "STITEK Bontang"  # Class attribute

    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    def perkenalan_diri(self):
        return f"Halo, saya {self.nama} ({self.nim}), jurusan {self.jurusan}, IPK {self.ipk}, dari {self.universitas}."

    def update_ipk(self, ipk_baru):
        self.ipk = ipk_baru

    def predikat_kelulusan(self):
        if self.ipk >= 3.5: return "Cum Laude"
        elif self.ipk >= 3.0: return "Sangat Memuaskan"
        elif self.ipk >= 2.5: return "Memuaskan"
        elif self.ipk >= 2.0: return "Lulus"
        return "Belum Lulus"

# 4. Instansiasi & Demonstrasi
mhs1 = Mahasiswa("Andi", "123", "Informatika", 3.6)
mhs2 = Mahasiswa("Budi", "124", "Sipil", 2.8)
mhs3 = Mahasiswa("Cici", "125", "Mesin", 1.9)

print(mhs1.perkenalan_diri(), "->", mhs1.predikat_kelulusan())
mhs2.update_ipk(3.2) # Demo update
print(mhs2.perkenalan_diri(), "->", mhs2.predikat_kelulusan())
print(mhs3.perkenalan_diri(), "->", mhs3.predikat_kelulusan())