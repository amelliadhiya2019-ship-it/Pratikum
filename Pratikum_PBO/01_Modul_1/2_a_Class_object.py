class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim
    
    def perkenalan(self):
        return f"Halo, saya {self.nama} dengan NIM {self.nim}"

# Pembuatan object
mhs1 = Mahasiswa("Budi Santoso", "TI001")
mhs2 = Mahasiswa("Siti Aminah", "TI002")

print(mhs1.perkenalan())
print(mhs2.perkenalan())

class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn
    
    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} dengan NIDN {self.nidn} sedang mengajar mata kuliah {mata_kuliah}."

# Pembuatan object
dosen1 = Dosen("Dr. John Doe", "NIDN001")
dosen2 = Dosen("Dr. Jane Smith", "NIDN002")

print(dosen1.ajar_mata_kuliah("Pemrograman Python"))
print(dosen2.ajar_mata_kuliah("Struktur Data"))