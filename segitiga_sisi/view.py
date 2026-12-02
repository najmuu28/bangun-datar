import os

from segitiga_sisi.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Sama Sisi")
        print("-----------------------------")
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
            sisi: float = float( input("Masukkan nilai sisi: ") )
            print(f"hasil hitung {hitung_luas(sisi)}")
        else:
            print("Pilihan tidak sesuai. Silakan ulangi lagi.")
