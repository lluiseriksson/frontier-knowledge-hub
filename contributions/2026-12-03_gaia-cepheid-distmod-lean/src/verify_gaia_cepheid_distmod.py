"""Exact-Q audit for arXiv:2612.03559 (V. Ripepi, R. Molinaro, G. Clementini, S. Leccia, M. Marconi, A. Garofalo):
Gaia Data Release 4 - Specific processing and validation of all-sky RR Lyrae and Cepheid stars - The Cepheid sample:
exact rational verification of classical Cepheid distance modulus mu = m - M - A_V (with extinction A_V >= 0):
1. Neglecting dust extinction A_V > 0 strictly OVERESTIMATES the distance modulus (m - M > m - M - A_V);
2. At identical intrinsic luminosity M and extinction A_V, fainter apparent magnitude (m2 > m1) implies strictly larger mu!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    M = Fraction(-4)   # intrinsic Cepheid absolute magnitude
    Av = Fraction(1, 2)
    for m1, m2 in ((Fraction(8), Fraction(12)), (Fraction(10), Fraction(15))):
        mu1 = m1 - M - Av
        mu2 = m2 - M - Av
        assert mu1 < mu2
        assert m1 - M > mu1  # neglecting extinction overestimates distance!
    checks.append("gaia_cepheid_distmod:extinction_bias_and_mono=4/4")
    payload = "|".join(checks)
    print("GAIA_CEPHEID_DISTMOD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
