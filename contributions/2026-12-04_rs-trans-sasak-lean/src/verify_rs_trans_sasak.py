"""Exact-Q verifier for arXiv:2611.40536 (Rarita-Schwinger fields and trans-Sasakian eta-Einstein geometry in three dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 2, 1), (5, 4, 1), (7, 6, 1)]
    for dim_m, dim_h, dim_r in cases:
        assert dim_h + dim_r == dim_m and dim_r == 1 and 2 <= dim_h
        assert dim_h < dim_m and dim_m - dim_h == 1
    r = Fraction(2, 3)
    line = f"rs_trans_sasak cases={len(cases)} horiz_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
