import os

from layang_layang.core import hitung_keliling, hitung_luas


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
        print("Kalkulator Layang-Layang")
        print("------------------------")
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

        if pilihan == 1:
            sisi_pendek = input_angka("Masukkan panjang sisi pendek: ")
            sisi_panjang = input_angka("Masukkan panjang sisi panjang: ")
            print(f"Keliling layang-layang: {hitung_keliling(sisi_pendek, sisi_panjang):.2f}")
        else:
            diagonal_1 = input_angka("Masukkan panjang diagonal pertama: ")
            diagonal_2 = input_angka("Masukkan panjang diagonal kedua: ")
            print(f"Luas layang-layang: {hitung_luas(diagonal_1, diagonal_2):.2f}")
        input("Tekan Enter untuk kembali...")