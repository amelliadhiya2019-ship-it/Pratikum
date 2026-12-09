class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Person: {self.nama} ({self.umur} tahun)"

class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama}, NIM {self.nim} ({self.umur} tahun)"

# Instansiasi objek
p = Person("Budi Santoso", 30)
mhs = Mahasiswa("Amellia Dhiya", 20, "202512016")

# Memanggil method info()
print(p.info())
print(mhs.info())