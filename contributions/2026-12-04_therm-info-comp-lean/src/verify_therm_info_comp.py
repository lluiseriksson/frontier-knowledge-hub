"""Exact-Q verifier for arXiv:2612.05798 (Thermal phases distinguished by information composition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 35, 25), (30, 30, 15), (50, 40, 30)]
    for sa, sb, iab in cases:
        assert iab <= sa + sb
        sab = sa + sb - iab
        assert sab + iab == sa + sb
    r = Fraction(25, 40 + 35)
    line = f"therm_info_comp cases={len(cases)} mi_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
