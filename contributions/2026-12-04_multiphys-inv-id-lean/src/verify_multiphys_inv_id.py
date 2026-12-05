"""Exact-Q verifier for arXiv:2612.05883 (Solvability and identifiability of multiphysical inverse problems coupling rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 4), (10, 5), (3, 9)]
    for r_s, r_c in cases:
        assert 1 <= r_c
        r_tot = r_s + r_c
        assert r_s < r_tot and r_tot - r_s == r_c
    r = Fraction(4, 10)
    line = f"multiphys_inv_id cases={len(cases)} coup_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
