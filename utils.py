import json
from models import Tugas

def validasi(data):
    if not data:
        print("Data kosong!")
        return False
    return True

def menu_input(data):
    try:
        jumlah = int(input("Masukan jumlah tugas yang akan di tambahkan : "))
        for i in range(jumlah):
            nama = input("Masukan nama tugas : ")
            for i in data:
                if i.nama.lower() == nama.lower():
                    print("Data Tugas Sudah Ada!")
                    return
            data.append(Tugas(nama))
            save_data(data)
        print("Tugas berhasil di tambahkan!")
    except:
        print("Input harus angka!")

def menu_tampil(data):
    if not validasi(data):
        return
    print("\n==== Daftar Tugas ====")
    for i, tugas in enumerate(data, start=1):
        print (f"{i}. {tugas}")

def menu_tandai(data):
    if not validasi(data):
        return
    try:
        menu_tampil(data)
        pilih = int(input("Pilih tugas nomor : "))
        if 1 <= pilih <= len(data):
            tugas = data[pilih - 1]
            tugas.selesai = not tugas.selesai
            save_data(data)
            if tugas.selesai:
                print("Tugas selesai ✔")
            else:
                print("Tugas dibatalkan ❌")
        else:
            print("Input tidak valid!")
    except ValueError:
        print("Input harus angka!")

def menu_hapus(data):
    if not validasi(data):
        return
    try:
        menu_tampil(data)
        pilih = int(input("Pilih tugas yang akan dihapus : "))
        if 1 <= pilih <= len(data):
            konfir = input("Yakin ingin menghapus tugas ini (y/n) : ")
            if konfir.lower() == "y":
                data.pop(pilih - 1)
                save_data(data)
                print("Data Berhasil Dihapus")
            else:
                print("Penghapusan dibatalkan")
        else:
            print("Input tidak valid!")
    except ValueError:
        print("Input harus angka!")

def menu_ubah(data):
    if not validasi(data):
        return
    try:
        menu_tampil(data)
        pilih = int(input("Pilih tugas yang akan diubah : "))
        if 1 <= pilih <= len(data):
            tugas_baru = input("Masukan tugas baru : ")
            tugas = data[pilih - 1]
            tugas.nama = tugas_baru
            save_data(data)
            print("Tugas berhasil di ubah!")
        else:
            print("Input tidak valid!")
    except ValueError:
        print("Input harus angka!")

def save_data(data):
    with open("data_tugas.json", "w") as file:
        json.dump([s.to_d() for s in data], file, indent=4)

def load_data():
    try:
        with open("data_tugas.json", "r") as file:
            data_json = json.load(file)
            return [
                Tugas(i["nama"], i["selesai"])
                for i in data_json
            ]
    except(FileNotFoundError, json.JSONDecodeError):
        return []