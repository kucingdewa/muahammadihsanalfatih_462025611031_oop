class kucing:
    def __init__(self, jenis, warna, kelamin):
        self.jenis = jenis
        self.warna = warna 
        self.kelamin = kelamin
    def kocheng(self):
        print(f"jenis kucing dia adalah {self.jenis} warna nya {self.warna} kelamin {self.kelamin}")
kucing_ahmad = kucing("anggora", "orange", "jantan")
kucing_ali = kucing("jsh", "abu", "betina")
kucing_ahmad.kocheng()
kucing_ali.kocheng()
