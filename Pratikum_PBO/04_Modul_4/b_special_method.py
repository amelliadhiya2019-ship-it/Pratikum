class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # b. Mengembalikan panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # c. Dua mahasiswa dianggap sama jika nilainya sama
    def __eq__(self, other):
        if isinstance(other, Mahasiswa):
            return self.nilai == other.nilai
        return NotImplemented


if __name__ == "__main__":
    # a. Contoh penggunaan awal
    a = Mahasiswa("Pouster", 80)
    b = Mahasiswa("Ahmad", 90)

    print(a)
    print(b)

    if b > a:
        print(f"{b.nama} memiliki nilai lebih tinggi")

    print("Total nilai:", a + b)
    print("Nilai Ahmad x 2 =", b * 2)

    # d. Buat minimal 2 objek Mahasiswa dan tampilkan sesuai ketentuan
    print("\n--- Latihan d ---")
    m1 = Mahasiswa("Rina", 85)
    m2 = Mahasiswa("Budi", 85)
    m3 = Mahasiswa("Citra", 75)

    # Representasi string (print(obj)) dan panjang nama (len(obj))
    print(m1, "| Panjang nama:", len(m1))
    print(m2, "| Panjang nama:", len(m2))
    print(m3, "| Panjang nama:", len(m3))

    # Perbandingan kesetaraan nilai menggunakan ==
    print("Apakah nilai m1 sama dengan m2 (m1 == m2)?", m1 == m2)
    print("Apakah nilai m1 sama dengan m3 (m1 == m3)?", m1 == m3)

    # Operasi matematika m1 + m2 dan m1 * 2
    print("m1 + m2 =", m1 + m2)
    print("m1 * 2 =", m1 * 2)

    # Mengurutkan dengan sorted() dan key=lambda tanpa __lt__
    list_mahasiswa = [m1, m2, m3]
    terurut = sorted(list_mahasiswa, key=lambda x: x.nilai)
    print("Urutan berdasarkan nilai (terkecil ke terbesar):")
    for m in terurut:
        print(" -", m)