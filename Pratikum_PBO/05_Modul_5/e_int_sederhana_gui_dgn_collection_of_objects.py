import tkinter as tk
from tkinter import messagebox, ttk


class Tugas:
    def __init__(self, judul, kategori="Umum", selesai=False):
        self.judul = judul
        self.kategori = kategori
        self.selesai = selesai

    def status_teks(self):
        return "Selesai" if self.selesai else "Belum Selesai"


class AplikasiToDoList:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Tugas (To-Do List)")
        self.root.geometry("680x440")

        # List of objects untuk menyimpan data tugas
        self.daftar_tugas = []

        # Frame input
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack()

        tk.Label(frame_input, text="Tugas:").grid(row=0, column=0, sticky=tk.W)
        self.entry_judul = tk.Entry(frame_input, width=35)
        self.entry_judul.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Kategori:").grid(row=1, column=0, sticky=tk.W)
        self.entry_kategori = tk.Entry(frame_input, width=35)
        self.entry_kategori.insert(0, "Umum")
        self.entry_kategori.grid(row=1, column=1, padx=5, pady=5)

        # Frame tombol aksi
        frame_tombol = tk.Frame(root, padx=10, pady=5)
        frame_tombol.pack()

        tk.Button(frame_tombol, text="Tambah", command=self.tambah_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Edit", command=self.edit_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Tandai Selesai", command=self.tandai_selesai).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Hapus", command=self.hapus_tugas).pack(side=tk.LEFT, padx=4)

        # Frame tabel Treeview + Scrollbar
        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        cols = ("No", "Tugas", "Kategori", "Status")
        self.tree = ttk.Treeview(frame_tabel, columns=cols, show="headings")
        self.tree.heading("No", text="No")
        self.tree.heading("Tugas", text="Tugas")
        self.tree.heading("Kategori", text="Kategori")
        self.tree.heading("Status", text="Status")

        self.tree.column("No", width=45, anchor=tk.CENTER)
        self.tree.column("Tugas", width=320, anchor=tk.W)
        self.tree.column("Kategori", width=130, anchor=tk.W)
        self.tree.column("Status", width=120, anchor=tk.CENTER)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<<TreeviewSelect>>", self.isi_form_dari_tabel)

    def _get_index_terpilih(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih salah satu tugas di tabel terlebih dahulu!")
            return None
        return self.tree.index(selected[0])

    def refresh_tabel(self):
        self.tree.delete(*self.tree.get_children())
        for idx, tugas in enumerate(self.daftar_tugas, start=1):
            self.tree.insert("", tk.END, values=(idx, tugas.judul, tugas.kategori, tugas.status_teks()))

    def isi_form_dari_tabel(self, _event):
        selected = self.tree.selection()
        if selected:
            idx = self.tree.index(selected[0])
            tugas = self.daftar_tugas[idx]
            self.entry_judul.delete(0, tk.END)
            self.entry_judul.insert(0, tugas.judul)
            self.entry_kategori.delete(0, tk.END)
            self.entry_kategori.insert(0, tugas.kategori)

    def tambah_tugas(self):
        judul = self.entry_judul.get().strip()
        kategori = self.entry_kategori.get().strip() or "Umum"

        if not judul:
            messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
            return

        self.daftar_tugas.append(Tugas(judul, kategori))
        self.refresh_tabel()
        self.entry_judul.delete(0, tk.END)
        messagebox.showinfo("Sukses", "Tugas berhasil ditambahkan!")

    def edit_tugas(self):
        idx = self._get_index_terpilih()
        if idx is None:
            return

        judul_baru = self.entry_judul.get().strip()
        kategori_baru = self.entry_kategori.get().strip() or "Umum"

        if not judul_baru:
            messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
            return

        self.daftar_tugas[idx].judul = judul_baru
        self.daftar_tugas[idx].kategori = kategori_baru
        self.refresh_tabel()
        messagebox.showinfo("Sukses", "Tugas berhasil diperbarui!")

    def tandai_selesai(self):
        idx = self._get_index_terpilih()
        if idx is None:
            return

        # Toggle status selesai / belum selesai
        self.daftar_tugas[idx].selesai = not self.daftar_tugas[idx].selesai
        self.refresh_tabel()

    def hapus_tugas(self):
        idx = self._get_index_terpilih()
        if idx is None:
            return

        del self.daftar_tugas[idx]
        self.refresh_tabel()
        self.entry_judul.delete(0, tk.END)
        messagebox.showinfo("Sukses", "Tugas berhasil dihapus!")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiToDoList(root)
    root.mainloop()