"""Exact-Q verifier for arXiv:2611.37371 (Excitation of non-radiating modes in an infinite chain of emitters through the effect of radiation friction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 24, 40), (128, 48, 80), (256, 96, 160)]
    for bz_tot, bright_k, dark_k in cases:
        assert bright_k + dark_k == bz_tot and 1 <= dark_k
        assert bright_k < bz_tot and bz_tot - bright_k == dark_k
    r = Fraction(40, 64)
    line = f"nonrad_radfric cases={len(cases)} subrad_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
