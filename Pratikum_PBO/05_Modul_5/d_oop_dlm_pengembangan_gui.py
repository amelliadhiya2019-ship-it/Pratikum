import tkinter as tk
from tkinter import messagebox


class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu (C ke F)")
        self.root.geometry("320x220")

        # a. Komponen GUI untuk konversi Celsius ke Fahrenheit
        self.label_celsius = tk.Label(root, text="Masukkan Suhu (°C):", font=("Arial", 11))
        self.label_celsius.pack(pady=(15, 5))

        self.entry_celsius = tk.Entry(root, font=("Arial", 12), justify=tk.CENTER)
        self.entry_celsius.pack(pady=5)

        self.button_konversi = tk.Button(root, text="Konversi ke °F", font=("Arial", 11), command=self.konversi)
        self.button_konversi.pack(pady=10)

        self.label_hasil = tk.Label(root, text="Hasil: - °F", font=("Arial", 12, "bold"))
        self.label_hasil.pack(pady=5)

    # c. Validasi input dan perhitungan konversi
    def konversi(self):
        nilai_teks = self.entry_celsius.get().strip()

        if not nilai_teks:
            messagebox.showwarning("Peringatan", "Input suhu tidak boleh kosong!")
            return

        try:
            celsius = float(nilai_teks)
        except ValueError:
            messagebox.showerror("Error Input", "Masukkan angka yang valid (misal: 30 atau -5.5)!")
            return

        fahrenheit = (celsius * 9 / 5) + 32
        self.label_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()