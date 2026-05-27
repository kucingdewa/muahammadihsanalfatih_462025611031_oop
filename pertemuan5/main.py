class wallet:
    __nama = ""
    __saldo = 0
    __no_hp = ""
    __pin = ""
    def __init__(self, nama, saldo, no_hp, pin):
        self.__nama = nama 
        self.__saldo = saldo
        self.__no_hp = no_hp
        self.__pin = pin

    def get_nama(self):
        return self.__nama
    def get_saldo(self):
        return self.__saldo
    def get_no_hp(self):
        return self.__no_hp
    def cek_saldo(self, pin=None):
        if pin != self.__pin:
            print("pin salah, tidak dapat menampilakn saldo e-wallet anda")
            return
        print(f"saldo anda saat ini: {self.__saldo}")
    def top_up(self, jumlah, pin=None):
        if pin != self.__pin:
            print("pin yang anda masukan salah, tidak dapat menjalankan perintah")
            return
        if jumlah <= 0:
            print("jumlah top up harus lebih besar dari 0")
            return
        self.__saldo += jumlah
        print(f"topup sebesar {jumlah} berhasil. saldo sekarang {self.__saldo}")

    def tarik_tunai(self, jumlah, pin=None):
        if pin != self.__pin:
            print("pin salah. tidak dapat menjalankan perintah")
        return
        if jumlah <= 0 :
            print("jumlah yang mau di tarik harus lebih dari 0")
        return
        if jumlah > self.__saldo:
            print("saldo anda tidak mencukupi")
        return
        self.__saldo -= jumlah
        print(f"Tarik tunai sebesar {jumlah} berhasil. Saldo sekarang: {self.__saldo}")
    
wallet1 = wallet("ali", 1000000, "0877654321", "232323")
wallet1.cek_saldo("232323")
wallet1.top_up(500000, "232323")
wallet1.tarik_tunai(200000, "232323")

