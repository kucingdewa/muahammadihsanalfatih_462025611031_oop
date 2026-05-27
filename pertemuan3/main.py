class kalkulator_geometri:
    pi = 3.14
    def __init__ (self, nama):
        self.nama = nama 
    def sapa_pengguna (self):
        print(f"halo {self.nama}")
    @staticmethod
    def luas_persegi(sisi):
        return sisi * sisi
    @staticmethod
    def keliling_persegi(sisi):
        return 4 * sisi 
    @staticmethod
    def luas_persegi_panjang(lebar, panjang):
        return panjang * panjang
    @staticmethod
    def keliling_persegi_panjang(lebar, panjang):
        return 2 * (lebar, panjang)
    @staticmethod
    def luas_lingkaran(r):
        return pi * r * r
    @staticmethod
     def keliling_lingkaran(r):
        return 2 * pi * r
    @staticmethod
    def luas_segitiga(alas, tinggi):
        return alas * tinggi / 2
    @staticmethod
    def volume_kubus(sisi):
        return sisi ** 3 
    @staticmethod
    def volume_balok(panjang, lebar, tinggi):
        return panjang * lebar * tinggi

nama1 = kalkulator_geometri("ali")
print("=" * 40)
nama1.sapa_pengguna()
print("=" * 40)
print("--- bangun datar ---")
print("=" * 40)
print(f"luas_persegi = {kalkulator_geometri.luas_persegi(5)}")
print(f"keliling persegi = {kalkulator_geometri.keliling_persegi(5)}")
print(f"luas persegi panjang = {kalkulator_geometri.luas_lingkaran_panjang(4, 5)}")
print(f"keliling persegi panjang = {kalkulator_geometri.keliling_persegi_panjang(4, 5)}")
print(f"luas lingkaran = {kalkulator_geometri.luas_lingkaran(7)}")
print(f"keliling lingkaran = {kalkulator_geometri.keliling_lingkaran(7)}")
print("=" * 40)
print("--- bangun ruang ---")
print("=" * 40)
print(f"volume kubus = {volume_kubus(6)}")
print(f"volume balok = {volume_balok(4, 5, 6)}")


