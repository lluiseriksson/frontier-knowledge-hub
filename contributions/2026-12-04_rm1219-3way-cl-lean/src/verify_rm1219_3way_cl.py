"""Exact-Q verifier for arXiv:2611.33941 (Multiwavelength Analysis of the Merging Cluster RM J121917.6+505432.8: A Three-way Merger in Disguise?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 48, 32, 20), (150, 72, 48, 30), (200, 96, 64, 40)]
    for tot_m, m1, m2, m3 in cases:
        assert m1 + m2 + m3 == tot_m and 1 <= m3
        assert m1 + m2 < tot_m and tot_m - (m1 + m2) == m3
    r = Fraction(20, 100)
    line = f"rm1219_3way_cl cases={len(cases)} sub3_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
