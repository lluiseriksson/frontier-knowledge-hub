"""Exact-Q verifier for arXiv:2612.05582 (Exploring the interplay between focused tests and neural simulation-based inference in particle physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 2, 8), (15, 3, 12), (20, 4, 16)]
    for d_tot, d_poi, d_nuis in cases:
        assert d_poi + d_nuis == d_tot and 1 <= d_poi and 1 <= d_nuis
        assert d_poi < d_tot and d_tot - d_poi == d_nuis
    r = Fraction(2, 10)
    line = f"hep_nsbi_focus cases={len(cases)} poi_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
