class klub:
    def __init__(self, namaklub):
        self.namaklub = namaklub
class pemain(klub):
    def __init__(self, namaklub, nama):
        super().__init__(namaklub)
        self.nama = nama
class pertandingan(pemain):
    super().__init__(nama, namaklub)
    @property
    def pertnadingan()