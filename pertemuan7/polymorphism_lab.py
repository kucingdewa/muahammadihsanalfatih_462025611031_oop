class AlatPembayaran:
    def proses_bayar(self, jumlah):
        raise NotImplementedError("Subclass harus mengimplementasikan method ini")


class KartuKredit(AlatPembayaran):
    def __init__(self, nomor_kartu, pemilik, limit):
        self.nomor_kartu = nomor_kartu
        self.pemilik = pemilik
        self.limit = limit
        self.saldo_terpakai = 0
    
    def proses_bayar(self, jumlah):
        if self.saldo_terpakai + jumlah <= self.limit:
            self.saldo_terpakai += jumlah
            print(f"KARTU KREDIT: Pembayaran sebesar Rp{jumlah:,.0f} berhasil.")
            print(f"  - Pemilik    : {self.pemilik}")
            print(f"  - Limit      : Rp{self.limit:,.0f}")
            print(f"  - Sisa limit : Rp{self.limit - self.saldo_terpakai:,.0f}")
            return True
        else:
            print(f"KARTU KREDIT: Pembayaran Rp{jumlah:,.0f} gagal. Melebihi limit kartu.")
            return False


class EWallet(AlatPembayaran):
    def __init__(self, nomor_telepon, provider, saldo):
        self.nomor_telepon = nomor_telepon
        self.provider = provider
        self.saldo = saldo
    
    def proses_bayar(self, jumlah):
        if self.saldo >= jumlah:
            self.saldo -= jumlah
            print(f"E-WALLET ({self.provider}): Pembayaran sebesar Rp{jumlah:,.0f} berhasil.")
            print(f"  - Nomor telepon : {self.nomor_telepon}")
            print(f"  - Sisa saldo    : Rp{self.saldo:,.0f}")
            return True
        else:
            print(f"E-WALLET ({self.provider}): Pembayaran Rp{jumlah:,.0f} gagal. Saldo tidak mencukupi.")
            return False


def jalankan_transaksi(objek_pembayaran, nominal):
    print("\n" + "="*50)
    print(f"Memproses transaksi sebesar Rp{nominal:,.0f}...")
    hasil = objek_pembayaran.proses_bayar(nominal)
    if hasil:
        print("Status: SUKSES")
    else:
        print("Status: GAGAL")
    print("="*50)


if __name__ == "__main__":
    print("DEMONSTRASI METHOD OVERRIDING dan DUCK TYPING")
    print("---------------------------------------------")
    
    kartu_andy = KartuKredit("1234-5678-9012-3456", "Andy Prasetyo", 5_000_000)
    gopay_siti = EWallet("08123456789", "GoPay", 1_500_000)
    
    print("\n>>> Pemanggilan langsung method proses_bayar (membuktikan method overriding):")
    kartu_andy.proses_bayar(2_500_000)
    gopay_siti.proses_bayar(500_000)
    
    print("\n\n>>> DEMONSTRASI DUCK TYPING:")
    print("Fungsi 'jalankan_transaksi' tidak peduli tipe objek, asalkan memiliki method 'proses_bayar'.")
    
    jalankan_transaksi(kartu_andy, 3_000_000)
    jalankan_transaksi(gopay_siti, 1_200_000)
    
    class UangTunai:
        def __init__(self, jumlah_di_tangan):
            self.uang_tunai = jumlah_di_tangan
        
        def proses_bayar(self, jumlah):
            if self.uang_tunai >= jumlah:
                self.uang_tunai -= jumlah
                print(f"UANG TUNAI: Pembayaran Rp{jumlah:,.0f} berhasil. Sisa uang: Rp{self.uang_tunai:,.0f}")
                return True
            else:
                print(f"UANG TUNAI: Uang tidak cukup.")
                return False
    
    uang_budi = UangTunai(750_000)
    print("\n>>> Bukti duck typing: Kelas UangTunai TIDAK mewarisi AlatPembayaran, tetapi memiliki method yang sama.")
    jalankan_transaksi(uang_budi, 300_000)
    jalankan_transaksi(uang_budi, 500_000)
    
    print("\nKesimpulan: Python mendukung duck typing. Selama suatu objek memiliki method yang dipanggil, ")
    print("objek tersebut dapat digunakan. Inilah inti dari 'Jika berperilaku seperti bebek, maka ia bebek'.")
