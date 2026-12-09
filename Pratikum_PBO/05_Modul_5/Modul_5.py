import tkinter as tk
from tkinter import ttk, messagebox

class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = float(ipk)

    def info(self):
        return f"{self.nim} - {self.nama} ({self.jurusan}) | IPK: {self.ipk:.2f}"

    def update_ipk(self, ipk_baru):
        self.ipk = float(ipk_baru)


class SistemManajemenMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("760x520")
        self.data_mhs = {}  # Dictionary dengan NIM sebagai key

        self._buat_gui()

    def _buat_gui(self):
        # 1. Frame Input
        f_input = ttk.LabelFrame(self.root, text="Data Mahasiswa", padding=10)
        f_input.pack(fill="x", padx=10, pady=5)

        labels = ["NIM", "Nama", "Jurusan", "IPK"]
        self.entries = {}
        for i, lbl in enumerate(labels):
            ttk.Label(f_input, text=lbl).grid(row=i // 2, column=(i % 2) * 2, sticky="w", padx=5, pady=3)
            ent = ttk.Entry(f_input, width=28)
            ent.grid(row=i // 2, column=(i % 2) * 2 + 1, padx=5, pady=3)
            self.entries[lbl.lower()] = ent

        # 2. Frame Tombol CRUD
        f_btn = ttk.Frame(self.root)
        f_btn.pack(fill="x", padx=10, pady=5)
        ttk.Button(f_btn, text="Tambah", command=self.tambah).pack(side="left", padx=3)
        ttk.Button(f_btn, text="Update IPK", command=self.update).pack(side="left", padx=3)
        ttk.Button(f_btn, text="Hapus", command=self.hapus).pack(side="left", padx=3)
        ttk.Button(f_btn, text="Reset Form", command=self.clear_form).pack(side="left", padx=3)

        # 3. Frame Pencarian & Filter
        f_filter = ttk.LabelFrame(self.root, text="Pencarian & Filter", padding=8)
        f_filter.pack(fill="x", padx=10, pady=5)

        ttk.Label(f_filter, text="Cari (NIM/Nama):").pack(side="left", padx=3)
        self.ent_cari = ttk.Entry(f_filter, width=20)
        self.ent_cari.pack(side="left", padx=3)
        ttk.Button(f_filter, text="Cari", command=self.cari).pack(side="left", padx=3)

        ttk.Label(f_filter, text="Filter Jurusan:").pack(side="left", padx=(15, 3))
        self.cb_jurusan = ttk.Combobox(f_filter, width=18, state="readonly")
        self.cb_jurusan.pack(side="left", padx=3)
        self.cb_jurusan.bind("<<ComboboxSelected>>", lambda e: self.filter_jurusan())

        ttk.Button(f_filter, text="Tampilkan Semua", command=self.tampilkan_semua).pack(side="left", padx=5)

        # 4. Tabel Treeview
        cols = ("NIM", "Nama", "Jurusan", "IPK")
        self.tree = ttk.Treeview(self.root, columns=cols, show="headings", height=11)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=150 if c != "IPK" else 80, anchor="center" if c in ("NIM", "IPK") else "w")
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.pilih_baris)

        # 5. Frame Fitur Tambahan (Rata-rata, IPK Tertinggi, Ekspor TXT)
        f_extra = ttk.Frame(self.root)
        f_extra.pack(fill="x", padx=10, pady=8)
        ttk.Button(f_extra, text="Rata-rata IPK", command=self.hitung_rata_ipk).pack(side="left", padx=3)
        ttk.Button(f_extra, text="IPK Tertinggi", command=self.ipk_tertinggi).pack(side="left", padx=3)
        ttk.Button(f_extra, text="Ekspor Semua ke TXT", command=self.ekspor_txt).pack(side="right", padx=3)

    # --- VALIDASI & HELPER ---
    def validasi_input(self, cek_nim=True):
        nim = self.entries["nim"].get().strip()
        nama = self.entries["nama"].get().strip()
        jurusan = self.entries["jurusan"].get().strip()
        ipk_str = self.entries["ipk"].get().strip()

        if not (nim and nama and jurusan and ipk_str):
            messagebox.showwarning("Peringatan", "Semua field wajib diisi!")
            return None
        if cek_nim and nim in self.data_mhs:
            messagebox.showerror("Error", "NIM sudah terdaftar!")
            return None
        try:
            ipk = float(ipk_str)
            if not (0.0 <= ipk <= 4.0):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "IPK harus berupa angka antara 0.00 - 4.00!")
            return None
        return nim, nama, jurusan, ipk

    def refresh_tabel(self, daftar=None):
        self.tree.delete(*self.tree.get_children())
        sumber = daftar if daftar is not None else self.data_mhs.values()
        for m in sumber:
            self.tree.insert("", "end", values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))
        # Perbarui daftar jurusan di combobox
        jurusan_unik = sorted({m.jurusan for m in self.data_mhs.values()})
        self.cb_jurusan["values"] = ["Semua"] + jurusan_unik

    def clear_form(self):
        for ent in self.entries.values():
            ent.delete(0, "end")

    def pilih_baris(self, _):
        sel = self.tree.selection()
        if sel:
            vals = self.tree.item(sel[0], "values")
            for k, val in zip(["nim", "nama", "jurusan", "ipk"], vals):
                self.entries[k].delete(0, "end")
                self.entries[k].insert(0, val)

    # --- OPERASI CRUD & KOLEKSI ---
    def tambah(self):
        data = self.validasi_input(cek_nim=True)
        if data:
            nim, nama, jurusan, ipk = data
            self.data_mhs[nim] = Mahasiswa(nim, nama, jurusan, ipk)
            self.refresh_tabel()
            self.clear_form()
            messagebox.showinfo("Sukses", "Data mahasiswa berhasil ditambahkan.")

    def update(self):
        nim = self.entries["nim"].get().strip()
        if nim not in self.data_mhs:
            messagebox.showerror("Error", "NIM tidak ditemukan!")
            return
        try:
            ipk = float(self.entries["ipk"].get().strip())
            if not (0.0 <= ipk <= 4.0):
                raise ValueError
            self.data_mhs[nim].update_ipk(ipk)
            self.data_mhs[nim].nama = self.entries["nama"].get().strip() or self.data_mhs[nim].nama
            self.data_mhs[nim].jurusan = self.entries["jurusan"].get().strip() or self.data_mhs[nim].jurusan
            self.refresh_tabel()
            messagebox.showinfo("Sukses", "Data berhasil diperbarui.")
        except ValueError:
            messagebox.showerror("Error", "IPK harus angka 0.00 - 4.00!")

    def hapus(self):
        nim = self.entries["nim"].get().strip()
        if nim in self.data_mhs:
            del self.data_mhs[nim]
            self.refresh_tabel()
            self.clear_form()
            messagebox.showinfo("Sukses", "Data mahasiswa dihapus.")
        else:
            messagebox.showerror("Error", "Pilih data atau masukkan NIM yang valid!")

    def tampilkan_semua(self):
        self.ent_cari.delete(0, "end")
        self.cb_jurusan.set("Semua")
        self.refresh_tabel()

    def cari(self):
        keyword = self.ent_cari.get().strip().lower()
        hasil = [m for m in self.data_mhs.values() if keyword in m.nim.lower() or keyword in m.nama.lower()]
        self.refresh_tabel(hasil)

    def filter_jurusan(self):
        pilihan = self.cb_jurusan.get()
        if pilihan == "Semua" or not pilihan:
            self.refresh_tabel()
        else:
            hasil = [m for m in self.data_mhs.values() if m.jurusan == pilihan]
            self.refresh_tabel(hasil)

    # --- FITUR TAMBAHAN ---
    def hitung_rata_ipk(self):
        if not self.data_mhs:
            messagebox.showinfo("Rata-rata IPK", "Belum ada data mahasiswa.")
            return
        rata = sum(m.ipk for m in self.data_mhs.values()) / len(self.data_mhs)
        messagebox.showinfo("Rata-rata IPK", f"Total Mahasiswa: {len(self.data_mhs)}\nRata-rata IPK: {rata:.2f}")

    def ipk_tertinggi(self):
        if not self.data_mhs:
            messagebox.showinfo("IPK Tertinggi", "Belum ada data mahasiswa.")
            return
        tertinggi = max(self.data_mhs.values(), key=lambda m: m.ipk)
        messagebox.showinfo("Mahasiswa IPK Tertinggi", f"Peraih IPK Tertinggi:\n{tertinggi.info()}")

    def ekspor_txt(self):
        if not self.data_mhs:
            messagebox.showwarning("Peringatan", "Tidak ada data untuk diekspor!")
            return
        with open("data_mahasiswa.txt", "w", encoding="utf-8") as f:
            f.write("=== DAFTAR DATA MAHASISWA ===\n")
            for i, m in enumerate(self.data_mhs.values(), 1):
                f.write(f"{i}. {m.info()}\n")
        messagebox.showinfo("Ekspor Berhasil", f"Semua ({len(self.data_mhs)}) data berhasil disimpan ke 'data_mahasiswa.txt'.")


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemManajemenMahasiswa(root)
    root.mainloop()