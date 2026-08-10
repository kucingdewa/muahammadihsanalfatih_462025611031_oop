import abc
import math
from datetime import datetime

class ParkirPenuhError(Exception):
    pass

class KendaraanTidakDitemukanError(Exception):
    pass

class Kendaraan(abc.ABC):
    def __init__(self, plat_nomor):
        self.__plat_nomor = plat_nomor
        self.__waktu_masuk = datetime.now()

    def get_plat_nomor(self):
        return self.__plat_nomor

    def get_waktu_masuk(self):
        return self.__waktu_masuk

    @abc.abstractmethod
    def hitung_biaya(self, jam):
        pass

class Motor(Kendaraan):
    TARIF_PER_JAM = 2000
    def hitung_biaya(self, jam):
        return jam * self.TARIF_PER_JAM

class Mobil(Kendaraan):
    TARIF_PER_JAM = 5000
    def hitung_biaya(self, jam):
        return jam * self.TARIF_PER_JAM

class Truk(Kendaraan):
    TARIF_PER_JAM = 10000
    def hitung_biaya(self, jam):
        return jam * self.TARIF_PER_JAM

class LahanParkir:
    def __init__(self, kapasitas=10):
        self.__kapasitas = kapasitas
        self.__slot_tersedia = kapasitas
        self.__daftar_kendaraan = {}

    def get_kapasitas(self):
        return self.__kapasitas

    def get_slot_tersedia(self):
        return self.__slot_tersedia

    def get_daftar_kendaraan(self):
        return self.__daftar_kendaraan.copy()

    def tambah_slot(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah slot tambahan harus lebih dari 0.")
        self.__kapasitas += jumlah
        self.__slot_tersedia += jumlah
        print(f"Slot berhasil ditambahkan. Kapasitas total: {self.__kapasitas}, slot tersedia: {self.__slot_tersedia}")

    def kendaraan_masuk(self, jenis, plat):
        if self.__slot_tersedia <= 0:
            raise ParkirPenuhError("Maaf, slot parkir sudah penuh!")

        jenis = jenis.lower()
        if jenis == "motor":
            kendaraan = Motor(plat)
        elif jenis == "mobil":
            kendaraan = Mobil(plat)
        elif jenis == "truk":
            kendaraan = Truk(plat)
        else:
            raise ValueError(f"Jenis kendaraan '{jenis}' tidak dikenal. Gunakan: motor, mobil, truk.")

        self.__daftar_kendaraan[plat] = kendaraan
        self.__slot_tersedia -= 1
        print(f"Kendaraan {jenis} dengan plat {plat} berhasil masuk. Slot tersisa: {self.__slot_tersedia}")

    def kendaraan_keluar(self, plat):
        if plat not in self.__daftar_kendaraan:
            raise KendaraanTidakDitemukanError(f"Kendaraan dengan plat {plat} tidak terdaftar!")

        kendaraan = self.__daftar_kendaraan[plat]
        waktu_masuk = kendaraan.get_waktu_masuk()
        waktu_keluar = datetime.now()
        durasi_detik = (waktu_keluar - waktu_masuk).total_seconds()
        durasi_jam = math.ceil(durasi_detik / 3600)
        if durasi_jam < 1:
            durasi_jam = 1

        biaya = kendaraan.hitung_biaya(durasi_jam)
        del self.__daftar_kendaraan[plat]
        self.__slot_tersedia += 1
        return biaya, durasi_jam, kendaraan.__class__.__name__

def main():
    lahan = LahanParkir(kapasitas=10)

    while True:
        print("\n" + "="*50)
        print("SISTEM MANAJEMEN PARKIR")
        print("="*50)
        print("1. Kendaraan Masuk")
        print("2. Kendaraan Keluar")
        print("3. Lihat Status Parkir")
        print("4. Keluar Aplikasi")
        print("5. Tambah Slot Parkir")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            try:
                jenis = input("Jenis kendaraan (motor/mobil/truk): ")
                plat = input("Plat nomor: ")
                lahan.kendaraan_masuk(jenis, plat)
            except ParkirPenuhError as e:
                print(f"[ERROR] {e}")
            except ValueError as e:
                print(f"[ERROR] {e}")
            except Exception as e:
                print(f"[ERROR] Terjadi kesalahan tak terduga: {e}")
            finally:
                print("Proses pemeriksaan kendaraan telah selesai dilakukan.")
                print(f"Slot tersisa: {lahan.get_slot_tersedia()} dari {lahan.get_kapasitas()}")

        elif pilihan == "2":
            try:
                plat = input("Masukkan plat nomor kendaraan yang keluar: ")
                biaya, durasi, jenis = lahan.kendaraan_keluar(plat)
                print(f"Kendaraan {jenis} dengan plat {plat} telah keluar.")
                print(f"Durasi parkir: {durasi} jam")
                print(f"Total biaya: Rp {biaya:,}")
            except KendaraanTidakDitemukanError as e:
                print(f"[ERROR] {e}")
            except Exception as e:
                print(f"[ERROR] Terjadi kesalahan tak terduga: {e}")
            finally:
                print("Proses pemeriksaan kendaraan telah selesai dilakukan.")
                print(f"Slot tersisa: {lahan.get_slot_tersedia()} dari {lahan.get_kapasitas()}")

        elif pilihan == "3":
            print("\n--- STATUS PARKIR ---")
            print(f"Kapasitas total: {lahan.get_kapasitas()}")
            print(f"Slot tersedia: {lahan.get_slot_tersedia()}")
            print(f"Slot terpakai: {lahan.get_kapasitas() - lahan.get_slot_tersedia()}")
            daftar = lahan.get_daftar_kendaraan()
            if daftar:
                print("Kendaraan yang sedang parkir:")
                for plat, obj in daftar.items():
                    masuk = obj.get_waktu_masuk().strftime("%H:%M:%S")
                    print(f"  - {plat} ({obj.__class__.__name__}) masuk pukul {masuk}")
            else:
                print("Tidak ada kendaraan yang sedang parkir.")

        elif pilihan == "4":
            print("Terima kasih telah menggunakan sistem parkir.")
            break

        elif pilihan == "5":

            try:
                tambahan = int(input("Masukkan jumlah slot tambahan: "))
                lahan.tambah_slot(tambahan)
            except ValueError as e:
                print(f"[ERROR] {e}")
            except Exception as e:
                print(f"[ERROR] Terjadi kesalahan tak terduga: {e}")
            finally:
                print("Proses penambahan slot telah selesai.")
                print(f"Slot tersisa: {lahan.get_slot_tersedia()} dari {lahan.get_kapasitas()}")

        else:
            print("Pilihan tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    main()
