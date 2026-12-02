import math

def hitung_luas(alas: float, tinggi: float) -> float:
    return 0.5 * alas * tinggi

def hitung_sisi_kaki(alas: float, tinggi: float) -> float:
    return math.sqrt( pow(tinggi, 2) + pow(alas / 2, 2) )

def hitung_keliling(alas: float, tinggi: float) -> float:
    return alas + 2 * hitung_sisi_kaki(alas, tinggi)
