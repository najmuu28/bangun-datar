import os

from segitiga_siku.core import hitung_keliling_segitiga_sku as hitung_keliling, hitung_luas_segitiga_sku as hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Siku-Siku")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int( input("Masukkan opsi: ") )
        
        if pilihan == 0:
            os.system("cls")
            break
    
        else:
            alas: int = int( input("Masukkan nilai alas: ") )
            tinggi: int = int( input("Masukkan nilai tinggi: ") )

            match pilihan:
                case 1:
                    print(F"hasil hitung {hitung_keliling(alas, tinggi)}")
                case 2:
                    print(f"hasil hitung {hitung_luas(alas, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")
    