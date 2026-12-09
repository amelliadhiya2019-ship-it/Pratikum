import math

class Bentuk:
    def luas(self):
        return 0

class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

# Demonstrasi pemanggilan method luas()
bentuk_dasar = Bentuk()
persegi = Persegi(5)
lingkaran = Lingkaran(7)

print(f"Luas Bentuk dasar: {bentuk_dasar.luas()}")
print(f"Luas Persegi: {persegi.luas()}")
print(f"Luas Lingkaran: {lingkaran.luas():.2f}")

# Demonstrasi polymorphism dalam satu koleksi
daftar_bentuk = [bentuk_dasar, persegi, lingkaran]
for b in daftar_bentuk:
    print(f"Hasil luas(): {b.luas():.2f}")