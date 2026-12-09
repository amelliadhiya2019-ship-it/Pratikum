import tkinter as tk
from tkinter import messagebox


class AplikasiGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi GUI Sederhana")
        self.root.geometry("300x230")

        # a. Label, Entry, dan Button
        self.label = tk.Label(root, text="Selamat Datang di Aplikasi GUI", font=("Arial", 12))
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)
        self.entry.insert(0, "Masukkan nama Anda")

        # b. Button untuk menampilkan isi Entry di messagebox
        self.button = tk.Button(root, text="Sapa", command=self.tampilkan_sapa)
        self.button.pack(pady=5)

        # c. Button untuk menghapus isi Entry
        self.clear_button = tk.Button(root, text="Hapus", command=self.hapus_entry)
        self.clear_button.pack(pady=5)

        self.exit_button = tk.Button(root, text="Keluar", command=root.quit)
        self.exit_button.pack(pady=5)

    def tampilkan_sapa(self):
        nama = self.entry.get()
        if nama:
            messagebox.showinfo("Sapaan", f"Halo, {nama}!")
        else:
            messagebox.showwarning("Peringatan", "Masukkan nama terlebih dahulu!")

    def hapus_entry(self):
        self.entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiGUI(root)
    root.mainloop()