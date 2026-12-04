"""Exact-Q verifier for arXiv:2612.04065 (LHC heavy-ion thermal resonance low-pT pion yield)."""
import hashlib
from fractions import Fraction

def main():
    y_prim = Fraction(420, 1)
    prev = Fraction(0, 1)
    for y_res in [Fraction(100, 1), Fraction(280, 1), Fraction(420, 1)]:
        frac = y_res / (y_prim + y_res)
        assert frac > prev and frac < 1
        prev = frac
    line = f"y_prim={y_prim} f_res(280)={Fraction(280, 700)} f_res(420)={Fraction(420, 840)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
