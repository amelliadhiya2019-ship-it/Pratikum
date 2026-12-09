from abc import ABC, abstractmethod
import math


class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari


class PersegiPanjang(Bentuk):
    def __init__(self, panjang, lebar, warna="Tidak ditentukan"):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self):
        return (
            f"Persegi Panjang (warna: {self.warna}, panjang: {self.panjang}, "
            f"lebar: {self.lebar}) -> Luas: {self.luas()}, Keliling: {self.keliling()}"
        )


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

    def keliling(self):
        return 4 * self.sisi


if __name__ == "__main__":
    # a. Contoh penggunaan awal
    l = Lingkaran(5)
    p = PersegiPanjang(4, 3, "Biru")

    print(f"Luas Lingkaran: {l.luas():.2f}")
    print(f"Keliling Lingkaran: {l.keliling():.2f}")
    print(f"Luas Persegi Panjang: {p.luas()}")
    print(f"Keliling Persegi Panjang: {p.keliling()}")

    # d. Tampilkan warna dalam info objek PersegiPanjang
    print(p.info())

    # b & c. Instansiasi Persegi dan tampilkan luas serta kelilingnya
    s = Persegi(6)
    print(f"Luas Persegi: {s.luas()}")
    print(f"Keliling Persegi: {s.keliling()}")