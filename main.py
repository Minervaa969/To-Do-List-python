from utils import *

data_tugas = load_data()

while True:
    print("\n===== TO DO LIST =====")
    print("1. Tambah Tugas")
    print("2. Lihat Tugas")
    print("3. Ubah tugas")
    print("4. Check/Uncheck Tugas")
    print("5. Hapus Tugas")
    print("6. Keluar")
    pilihan = input("\nMasukan Pilihan (1-6) : ")

    if pilihan == "1":
        menu_input(data_tugas)

    elif pilihan == "2":
        menu_tampil(data_tugas)

    elif pilihan == "3":
        menu_ubah(data_tugas)

    elif pilihan == "4":
        menu_tandai(data_tugas)

    elif pilihan == "5":
        menu_hapus(data_tugas)

    elif pilihan == "6":
        print("Terimakasih Telah Menggunakan Program Ini")
        break

    else:
        print("Pilihan tidak valid!")