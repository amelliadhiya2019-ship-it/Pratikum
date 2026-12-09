# Pendekatan OOP
class Persegi:
    def _init_(self, sisi):
        self.sisi = sisi

    def hitung_luas(self):
        return self.sisi * self.sisi

    def hitungan_keliling(self):
        return 4 * self.sisi

# Pembuatan Object
persegi = Persegi (5)
print (f"Luas persegi: {persegi.hitung_luas()}")
print (f"Keliling persegi: {persegi.hitungan_keliling()}")