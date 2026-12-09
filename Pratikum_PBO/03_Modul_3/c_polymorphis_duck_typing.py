class Laptop:
    def nyalakan(self):
        return "Laptop menyala, sistem operasi siap digunakan"

class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala, layar kunci terbuka"

def tes_nyala(obj):
    print(obj.nyalakan())

# Demonstrasi duck typing
laptop = Laptop()
smartphone = Smartphone()

tes_nyala(laptop)
tes_nyala(smartphone)