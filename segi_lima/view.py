import os

from segi_lima.core import hitung_keliling, hitung_luas


def bersihkan_layar() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def input_angka(pesan: str) -> float:
    while True:
        try:
            nilai = float(input(pesan))
            if nilai <= 0:
                print("Nilai harus lebih dari 0.")
                continue
            return nilai
        except ValueError:
            print("Masukkan angka yang valid.")


def tampilkan_submenu() -> None:
    while True:
        bersihkan_layar()
        print("Kalkulator Segi Lima Beraturan")
        print("------------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")
        try:
            pilihan = int(input("Masukkan opsi: "))
        except ValueError:
            print("Pilihan harus berupa angka.")
            continue
        if pilihan == 0:
            break
        if pilihan not in (1, 2):
            print("Pilihan tidak sesuai. Silakan ulangi lagi.")
            continue

        sisi = input_angka("Masukkan panjang sisi: ")
        if pilihan == 1:
            print(f"Keliling segi lima: {hitung_keliling(sisi):.2f}")
        else:
            print(f"Luas segi lima: {hitung_luas(sisi):.2f}")
        input("Tekan Enter untuk kembali...")