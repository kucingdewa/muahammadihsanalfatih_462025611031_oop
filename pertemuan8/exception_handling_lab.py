class SaldoMinimalError(Exception):
    pass

class BankAccount:
    def __init__(self, saldo, minimum=50000):
        self.saldo = saldo
        self.minimum = minimum

    def tarik(self, jumlah):
        if self.saldo - jumlah < self.minimum:
            raise SaldoMinimalError(f"Penarikan gagal. Saldo setelah penarikan: {self.saldo - jumlah} kurang dari saldo minimum {self.minimum}")
        self.saldo -= jumlah
        return self.saldo

try:
    akun = BankAccount(100000)
    akun.tarik(60000)
except SaldoMinimalError as e:
    print(f"Error: {e}")
finally:
    print("Proses pemeriksaan telah selesai dilakukan.")
