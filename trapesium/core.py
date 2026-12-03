def hitung_luas(alas_atas: float, alas_bawah: float, tinggi: float) -> float:
    return (alas_atas + alas_bawah) * tinggi / 2


def hitung_keliling(
    alas_atas: float, alas_bawah: float, sisi_kiri: float, sisi_kanan: float
) -> float:
    return alas_atas + alas_bawah + sisi_kiri + sisi_kanan