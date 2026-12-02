import math

def hitung_luas(sisi: float) -> float:
    return 0.25 * math.sqrt( 5 * (5 + 2 * math.sqrt(5)) ) * pow(sisi, 2)

def hitung_keliling(sisi: float) -> float:
    return 5 * sisi
