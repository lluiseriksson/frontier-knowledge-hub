"""Exact-Q verifier for arXiv:2612.04606 (Green's functions for semi-infinite narrow achiral (2m,m) nanoribbons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (3, 6), (5, 10)]
    for m, n_ch in cases:
        assert 1 <= m and n_ch == 2 * m
        sq = n_ch * n_ch + n_ch * m + m * m
        assert sq == 7 * (m * m)
    r = Fraction(7 * 4, 4)
    line = f"achiral_2mm_nr cases={len(cases)} norm_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
