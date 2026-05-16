class Tugas:
    def __init__(self, nama, selesai=False):
        self.nama = nama
        self.selesai = selesai

    def __str__(self):
        status = "[✔]" if self.selesai else "[ ]"
        return f"{status}  {self.nama}"
    
    def to_d(self):
        return {
            "nama" : self.nama,
            "selesai" : self.selesai
        }