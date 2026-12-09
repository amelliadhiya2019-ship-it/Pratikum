class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass


# b. Custom exception jika umur < 5
class UmurTerlaluMudaError(Exception):
    """Kesalahan jika umur kurang dari 5 tahun."""
    pass


# c. Custom exception jika umur > 100
class UmurTerlaluTuaError(Exception):
    """Kesalahan jika umur lebih dari 100 tahun."""
    pass


# e. Custom exception jika umur < 18 saat mendaftar akun
class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur belum memenuhi batas minimal pendaftaran akun (18+)."""
    pass


def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda (minimal 5 tahun).")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua (maksimal 100 tahun).")
    return umur


def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Pendaftaran akun hanya untuk umur 18 tahun ke atas.")
    return f"Akun berhasil didaftarkan untuk umur {umur} tahun."


if __name__ == "__main__":
    # d. Ulangi input hingga mendapat umur yang valid
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except (UmurTidakValidError, UmurTerlaluMudaError, UmurTerlaluTuaError) as e:
            print("Kesalahan:", e)
        else:
            print("Umur berhasil disimpan:", umur)
            break

    # Pengujian fungsi daftar_akun(umur)
    try:
        hasil_akun = daftar_akun(umur)
        print(hasil_akun)
    except AkunTidakDiizinkanError as e:
        print("Gagal daftar akun:", e)