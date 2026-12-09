class ProgramStudi:
    def __init__(self, kode, ketua):
        self.kode = kode                # public
        self._ketua = ketua             # protected
        self.__angaran = 500000000      # private


    # Getter & Setter protected
    def get_ketua(self):
        return self._ketua

    # Setter protected 
    def set_ketua(self, nama_baru):
        if not nama_baru: 
            raise ValueError("Nama ketua tidak boleh kosong.")
        self._ketua = nama_baru
    
    # Getter & Setter private
    def get_angaran(self):
        return self.__angaran
    
    # Getter private (wajib karena __anggaran private) 
    def set_angaran(self, nilai):
        if nilai < 0:
            raise ValueError("Angaran harus lebih dari 0.")
        self.__angaran = nilai

# Setter private
def set_anggaran(self, nilai):
    if nilai < 0:
        raise ValueError("Anggaran tidak boleh negatif.")
    self.__anggaran = nilai

def kurangi_anggaran(self, jumlah):
    if jumlah < 0:
        raise ValueError("Jumlah harus positif.")
        if jumlah > self.__anggaran:
            raise ValueError("Anggaran tidak mencukupi.")
            self.__anggaran -= jumlah
        return self.__anggaran

# Contoh penggunaan
if __name__ == "__main__":
    ps = ProgramStudi("TI", "Pak Wayan")
 
    print("Kode:", ps.kode)
    print("Ketua Prodi:", ps.get_ketua())
    print("Anggaran:", ps.get_anggaran())

    ps.set_ketua("Bu Diah")
    print("Ketua Prodi (baru):", ps.get_ketua())
    ps.kurangi_anggaran(100000000)
    print("Anggaran Tersisa:", ps.get_anggaran())