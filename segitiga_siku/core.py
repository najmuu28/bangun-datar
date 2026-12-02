import math

def hitung_luas_segitiga_sku(alas: float, tinggi: float) -> float:
    return 0.5 * alas * tinggi

def hitung_keliling_segitiga_sku(alas: float, tinggi: float) -> float:
    return alas + tinggi + hitung_sisi_miring(alas, tinggi)

def hitung_sisi_miring(alas: float, tinggi: float) -> float:
    return math.sqrt( pow(alas, 2) + pow(tinggi, 2) )