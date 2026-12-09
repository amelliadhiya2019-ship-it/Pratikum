from abc import ABC, abstractmethod


# 1. Abstraction
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass


class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        self.poin = poin

    def akses(self):
        return f"Hak akses member untuk {self.nama}: akses katalog dan promo member."

    # 2. Special Methods
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    def __add__(self, other):
        if isinstance(other, Member):
            return self.poin + other.poin
        raise TypeError("Penjumlahan hanya didukung antar objek Member")

    def __len__(self):
        return len(self.nama)


# 4. Custom Exception
class PoinTidakValidError(Exception):
    """Exception yang muncul jika nilai poin kurang dari 0."""
    pass


def input_poin(prompt):
    raw = input(prompt).strip()
    if raw == "":
        raise ValueError("Input poin tidak boleh kosong!")
    poin = int(raw)
    if poin < 0:
        raise PoinTidakValidError("Poin tidak boleh kurang dari 0!")
    return poin


if __name__ == "__main__":
    # 5. Buat 2 objek Member dan tampilkan
    m1 = Member("Amel", 120)
    m2 = Member("Friska", 85)

    print(m1)
    print(m2)
    print(m1.akses())
    print("Jumlah poin (m1 + m2):", m1 + m2)
    print("Panjang nama (len(m1)):", len(m1))

    # 3 & 4. Uji exception dengan input poin (termasuk poin negatif)
    print("\n--- Uji Input Poin Member ---")
    try:
        poin_baru = input_poin("Masukkan poin baru (coba masukkan angka negatif): ")
        m1.poin = poin_baru
        print("Poin berhasil diperbarui:", m1)
    except PoinTidakValidError as e:
        print("Kesalahan poin:", e)
    except ValueError as e:
        print("Kesalahan input:", e)