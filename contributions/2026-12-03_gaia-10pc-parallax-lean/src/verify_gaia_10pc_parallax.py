"""Exact-Q audit for arXiv:2612.03619 (Gaia Collaboration, P. Kervella, P. Panuzzo, F. Arenou, L. Lindegren, F. Thevenin):
Gaia Data Release 4: High-accuracy dynamics of the nearest stars:
exact rational verification of the trigonometric parallax-distance law d(pc) = 1000 / pi(mas):
1. Volume-limited 10 pc solar-neighborhood cut d <= 10 pc holds IFF parallax pi >= 100 mas;
2. Proxima Centauri (pi = 768 mas -> d = 1000/768 < 1.31 pc) has strictly larger parallax than Sirius (379 mas)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for pi_mas in (Fraction(768), Fraction(379), Fraction(100), Fraction(50)):
        d_pc = Fraction(1000) / pi_mas
        assert (d_pc <= 10) == (pi_mas >= 100)
    assert Fraction(1000, 768) < Fraction(1000, 379) < Fraction(10)
    checks.append("gaia_10pc_parallax:10pc_iff_100mas=4/4,proxima_sirius=1/1")
    payload = "|".join(checks)
    print("GAIA_10PC_PARALLAX:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
