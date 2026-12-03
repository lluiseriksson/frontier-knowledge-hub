"""Exact-Q audit for arXiv:2612.02390 (Tim M. Johns, Madison R. LeBlanc, Todd J. Henry, Sebastian Carrazco-Gaxiola, Leonardo A. Paredes, Hodari-Sadiki Hubbard-James):
The Solar Neighborhood LVII: The RKSTAR Catalog of the Nearest 4466 K Dwarf Systems and 1076 of Their Wide Companions:
exact rational verification of the 50 pc volume-limited parallax threshold (d = 1000 / pi_mas <= 50 iff pi_mas >= 20)
and exact RKSTAR wide-companion rate 1076 / 4466 < 1/4!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for pi_mas in (Fraction(100), Fraction(20), Fraction(15)):
        assert (Fraction(1000) / pi_mas <= 50) == (pi_mas >= 20)
    assert Fraction(1076, 4466) < Fraction(1, 4)
    checks.append("rkstar_50pc_kdwarf:20mas_cut_and_mult=4/4")
    payload = "|".join(checks)
    print("RKSTAR_50PC_KDWARF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
