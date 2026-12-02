import os

from belah_ketupat.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Belah Ketupat")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int( input("Masukkan opsi: ") )

        if pilihan == 0:
            os.system("cls")
            break
        elif pilihan == 1:
            sisi: float = float( input("Masukkan nilai sisi: ") )
            print(f"hasil hitung {hitung_keliling(sisi)}")
        elif pilihan == 2:
            diagonal_1: float = float( input("Masukkan nilai diagonal 1: ") )
            diagonal_2: float = float( input("Masukkan nilai diagonal 2: ") )
            print(f"hasil hitung {hitung_luas(diagonal_1, diagonal_2)}")
        else:
            print("Pilihan tidak sesuai. Silakan ulangi lagi.")
