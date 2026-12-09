class Kendaraan:
    # Class attribute
    bahan_bakar = "Bensin"

    # Constructor
    def __init__(self, merek, model, tahun):
        # Instance attributes
        self.merek = merek
        self.model = model
        self.tahun = tahun

    def info_kendaraan(self):
        return (f"Kendaraan {self.merek} {self.model} {self.tahun}")

    # Instansiasi object
kendaraan1=Kendaraan("Toyota", "Camry", 2020)

kendaraan2=Kendaraan("Honda", "Civic", 2021)

print(kendaraan1.info_kendaraan())
print(kendaraan2.info_kendaraan())
print(f"Bahan Bakar: {Kendaraan.bahan_bakar}")