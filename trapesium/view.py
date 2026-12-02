import os

from trapesium.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Trapesium")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int( input("Masukkan opsi: ") )

        if pilihan == 0:
            os.system("cls")
            break
        elif pilihan == 1:
            sisi_atas: float = float( input("Masukkan nilai sisi atas: ") )
            sisi_bawah: float = float( input("Masukkan nilai sisi bawah: ") )
            sisi_kiri: float = float( input("Masukkan nilai sisi kiri: ") )
            sisi_kanan: float = float( input("Masukkan nilai sisi kanan: ") )
            print(f"hasil hitung {hitung_keliling(sisi_atas, sisi_bawah, sisi_kiri, sisi_kanan)}")
        elif pilihan == 2:
            sisi_atas: float = float( input("Masukkan nilai sisi atas: ") )
            sisi_bawah: float = float( input("Masukkan nilai sisi bawah: ") )
            tinggi: float = float( input("Masukkan nilai tinggi: ") )
            print(f"hasil hitung {hitung_luas(sisi_atas, sisi_bawah, tinggi)}")
        else:
            print("Pilihan tidak sesuai. Silakan ulangi lagi.")
