class Penulis:
    def __init__(self, nama, negara=""):
        self.nama = nama
        self.negara = negara

    def profil(self):
        if self.negara:
            return f"{self.nama} ({self.negara})"
        return self.nama

class Buku:
    def __init__(self, judul, tahun_terbit, penulis):
        self.judul = judul
        self.tahun_terbit = tahun_terbit
        self.penulis = penulis  # Composition: Buku memiliki Penulis

    def info(self):
        return f"Buku '{self.judul}' ({self.tahun_terbit}) - Penulis: {self.penulis.profil()}"

# Instansiasi objek Penulis dan Buku
penulis_1 = Penulis("Andrea Hirata", "Indonesia")
buku_1 = Buku("Laskar Pelangi", 2005, penulis_1)

# Mengakses data penulis secara langsung maupun lewat method Buku
print("Nama penulis langsung:", buku_1.penulis.nama)
print("Profil penulis:", buku_1.penulis.profil())
print(buku_1.info())