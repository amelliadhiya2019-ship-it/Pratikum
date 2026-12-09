class BankAccount:
    def __init__(self, pemilik, saldo=0):
        self.pemilik = pemilik
        self.saldo = saldo
    
    def setor (self, jumlah):
        if jumlah > 0:
            self.saldo += jumlah
            return f"Berhasil setor {jumlah}.Saldo: {self.saldo}"
        return "Jumlah setor harus positif"

    def tarik(self, jumlah):
        if 0 < jumlah <= self.saldo:
            self.saldo -= jumlah
            return f"Berhasil tarik {jumlah}.Saldo: {self.saldo}"
        return "Saldo tidak mencukupi"
    
    def info_saldo(self):
        return f"Saldo {self.pemilik}: {self.saldo}"

class ManajerInventori:
    def __init__(self):
        self.barang = {}  # {nama: stok}

    def tambah_barang(self, nama, stok):
        self.barang[nama] = self.barang.get(nama, 0) + stok

    def hapus_barang(self, nama, stok):
        if nama in self.barang and self.barang[nama] >= stok:
            self.barang[nama] -= stok
            if self.barang[nama] == 0:
                del self.barang[nama]

    def lihat_inventori(self):
        return self.barang

# Testing
akun = BankAccount("Alice", 1000)
print(akun.setor(500))
print(akun.tarik(200))
print(akun.info_saldo())

inventori = ManajerInventori()
inventori.tambah_barang("Laptop", 10)
inventori.tambah_barang("Mouse", 50)
print(inventori.lihat_inventori())
inventori.hapus_barang("Laptop", 2)
print(inventori.lihat_inventori())