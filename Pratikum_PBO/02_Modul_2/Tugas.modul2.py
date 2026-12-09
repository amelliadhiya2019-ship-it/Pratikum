from datetime import date


class Buku:
    def __init__(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str):
        self.judul = judul                  # public
        self.penulis = penulis              # public
        self.kode_buku = kode_buku          # public
        self._stok = stok                   # protected
        self.__lokasi_rak = lokasi_rak      # private

    # Getter & Setter lokasi rak (private)
    def get_lokasi_rak(self) -> str:
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru: str):
        if not lokasi_baru:
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi_baru

    def tambah_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah penambahan stok harus lebih dari 0.")
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah pengurangan stok harus lebih dari 0.")
        if jumlah > self._stok:
            raise ValueError(f"Stok buku '{self.judul}' tidak mencukupi.")
        self._stok -= jumlah


class Peminjaman:
    def __init__(
        self,
        buku: Buku,
        tanggal_pinjam: str,
        tanggal_kembali: str | None = None,
        status: str = "Dipinjam",
    ):
        self.buku = buku                                    # association ke Buku
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status

    def info_peminjaman(self) -> str:
        kembali = self.tanggal_kembali if self.tanggal_kembali else "-"
        return (
            f"[{self.kode_buku}] {self.buku.judul} | "
            f"Pinjam: {self.tanggal_pinjam} | Kembali: {kembali} | "
            f"Status: {self.status}"
        )


class Anggota:
    def __init__(self, id_anggota: str, nama: str, maks_pinjam: int = 3, status_aktif: bool = True):
        self.id_anggota = id_anggota                # public
        self.nama = nama                            # public
        self._maks_pinjam = maks_pinjam             # protected
        self.__status_aktif = status_aktif          # private
        self.daftar_peminjaman: list[Peminjaman] = []  # aggregation

    # Getter & Setter status aktif (private)
    def get_status(self) -> bool:
        return self.__status_aktif

    def set_status(self, aktif: bool):
        self.__status_aktif = aktif

    def pinjam_buku(self, buku: Buku, tanggal_pinjam: str | None = None):
        if not self.__status_aktif:
            raise ValueError(f"Anggota '{self.nama}' sedang tidak aktif.")

        aktif_dipinjam = sum(1 for p in self.daftar_peminjaman if p.status == "Dipinjam")
        if aktif_dipinjam >= self._maks_pinjam:
            raise ValueError(f"Anggota '{self.nama}' sudah mencapai batas maksimal pinjam ({self._maks_pinjam}).")

        buku.kurangi_stok(1)
        tgl = tanggal_pinjam or str(date.today())
        peminjaman = Peminjaman(buku=buku, tanggal_pinjam=tgl, status="Dipinjam")
        self.daftar_peminjaman.append(peminjaman)

    def kembalikan_buku(self, kode_buku: str, tanggal_kembali: str | None = None):
        for p in self.daftar_peminjaman:
            if p.kode_buku == kode_buku and p.status == "Dipinjam":
                p.status = "Dikembalikan"
                p.tanggal_kembali = tanggal_kembali or str(date.today())
                p.buku.tambah_stok(1)
                return
        raise ValueError(f"Tidak ada peminjaman aktif dengan kode buku '{kode_buku}' untuk {self.nama}.")


class Perpustakaan:
    def __init__(self, nama: str):
        self.nama = nama
        self.__koleksi_buku: list[Buku] = []  # composition: Buku dibuat/dikelola di dalam Perpustakaan

    def tambah_buku(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str) -> Buku:
        buku = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.__koleksi_buku.append(buku)
        return buku

    def daftar_buku(self) -> list[Buku]:
        return list(self.__koleksi_buku)


# ==========================================
# Demonstrasi (Instansiasi & Output print)
# ==========================================
if __name__ == "__main__":
    # Composition: Perpustakaan membuat objek Buku
    perpus = Perpustakaan("Perpustakaan Kampus")
    b1 = perpus.tambah_buku("Pemrograman Python", "Budi Raharjo", "BK-001", 4, "Rak A1")
    b2 = perpus.tambah_buku("Basis Data Lanjut", "Siti Aminah", "BK-002", 3, "Rak B2")
    b3 = perpus.tambah_buku("Sistem Operasi", "Andi Wijaya", "BK-003", 2, "Rak C1")

    # Buat 2 anggota
    ang1 = Anggota("AGT-01", "Rina", maks_pinjam=3, status_aktif=True)
    ang2 = Anggota("AGT-02", "Doni", maks_pinjam=3, status_aktif=True)

    # Anggota 1 pinjam 2 buku
    ang1.pinjam_buku(b1, "2026-12-01")
    ang1.pinjam_buku(b2, "2026-12-01")

    # Anggota 2 pinjam 1 buku
    ang2.pinjam_buku(b3, "2026-12-02")

    # Pengembalian buku (Anggota 1 mengembalikan BK-001)
    ang1.kembalikan_buku("BK-001", "2026-12-02")

    # 1. Informasi buku dan stoknya
    print("=== INFORMASI BUKU & STOK ===")
    for b in perpus.daftar_buku():
        print(
            f"Kode: {b.kode_buku} | Judul: {b.judul} | Penulis: {b.penulis} | "
            f"Stok: {b._stok} | Rak: {b.get_lokasi_rak()}"
        )

    # 2. Informasi anggota
    print("\n=== INFORMASI ANGGOTA ===")
    for a in [ang1, ang2]:
        status_teks = "Aktif" if a.get_status() else "Nonaktif"
        print(
            f"ID: {a.id_anggota} | Nama: {a.nama} | "
            f"Maks Pinjam: {a._maks_pinjam} | Status: {status_teks}"
        )

    # 3. Daftar peminjaman masing-masing anggota
    print("\n=== DAFTAR PEMINJAMAN ANGGOTA ===")
    for a in [ang1, ang2]:
        print(f"Anggota: {a.nama} ({a.id_anggota})")
        if not a.daftar_peminjaman:
            print("  - Belum ada riwayat peminjaman")
        else:
            for p in a.daftar_peminjaman:
                print(f"  - {p.info_peminjaman()}")