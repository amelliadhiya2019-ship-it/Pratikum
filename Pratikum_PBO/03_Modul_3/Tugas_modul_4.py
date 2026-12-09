class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Karyawan: {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,}"


class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def info_gaji(self):
        total_gaji = self.gaji_pokok + self.tunjangan
        return (
            f"Manager: {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,} + "
            f"Tunjangan: Rp{self.tunjangan:,} = Total: Rp{total_gaji:,}"
        )


class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def info_gaji(self):
        total_gaji = self.gaji_pokok + self.bonus
        return (
            f"Programmer: {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,} + "
            f"Bonus: Rp{self.bonus:,} = Total: Rp{total_gaji:,}"
        )


class Departemen:
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []  # Composition: list of objects

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== Daftar Karyawan Departemen {self.nama_departemen} ===")
        for karyawan in self.daftar_karyawan:
            print(karyawan.info_gaji())


# Instansiasi 2 Manager dan 2 Programmer
mgr1 = Manager("Andi Wijaya", 8000000, 3000000)
mgr2 = Manager("Siti Rahma", 8500000, 3500000)

prog1 = Programmer("Rizky Pratama", 6500000, 2000000)
prog2 = Programmer("Nadia Putri", 7000000, 2500000)

# Membuat Departemen dan menambahkan karyawan
dept_it = Departemen("Teknologi Informasi")
dept_it.tambah_karyawan(mgr1)
dept_it.tambah_karyawan(mgr2)
dept_it.tambah_karyawan(prog1)
dept_it.tambah_karyawan(prog2)

# Menampilkan info gaji semua karyawan
dept_it.tampilkan_karyawan()