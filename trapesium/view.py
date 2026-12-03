import os

from trapesium.core import hitung_keliling, hitung_luas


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
        print("Kalkulator Trapesium")
        print("--------------------")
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

        alas_atas = input_angka("Masukkan panjang alas atas: ")
        alas_bawah = input_angka("Masukkan panjang alas bawah: ")
        if pilihan == 1:
            sisi_kiri = input_angka("Masukkan panjang sisi kiri: ")
            sisi_kanan = input_angka("Masukkan panjang sisi kanan: ")
            print(f"Keliling trapesium: {hitung_keliling(alas_atas, alas_bawah, sisi_kiri, sisi_kanan):.2f}")
        else:
            tinggi = input_angka("Masukkan tinggi: ")
            print(f"Luas trapesium: {hitung_luas(alas_atas, alas_bawah, tinggi):.2f}")
        input("Tekan Enter untuk kembali...")