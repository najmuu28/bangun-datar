import os

from jajar_genjang.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Jajar Genjang")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int( input("Masukkan opsi: ") )

        if pilihan == 0:
            os.system("cls")
            break
        elif pilihan == 1:
            alas: float = float( input("Masukkan nilai alas: ") )
            sisi_miring: float = float( input("Masukkan nilai sisi miring: ") )
            print(f"hasil hitung {hitung_keliling(alas, sisi_miring)}")
        elif pilihan == 2:
            alas: float = float( input("Masukkan nilai alas: ") )
            tinggi: float = float( input("Masukkan nilai tinggi: ") )
            print(f"hasil hitung {hitung_luas(alas, tinggi)}")
        else:
            print("Pilihan tidak sesuai. Silakan ulangi lagi.")
