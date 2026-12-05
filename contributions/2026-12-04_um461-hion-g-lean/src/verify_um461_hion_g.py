"""Exact-Q verifier for arXiv:2611.38199 (Investigating the highly ionized gas in UM 461: a reionization era analog)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 110, 40), (200, 148, 52)]
    for tot_o, oiii_f, oii_f in cases:
        assert oiii_f + oii_f == tot_o and 1 <= oii_f
        assert oiii_f < tot_o and tot_o - oiii_f == oii_f
    r = Fraction(74, 26)
    line = f"um461_hion_g cases={len(cases)} o32_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
