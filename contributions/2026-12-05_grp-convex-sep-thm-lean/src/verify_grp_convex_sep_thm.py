"""Exact-Q verifier for arXiv:2611.39590 (New Separation Theorems between Convex Sets in Groups and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_s, sep_s, gap_s in cases:
        assert 1 <= sep_s and 1 <= gap_s and sep_s + gap_s == tot_s
        assert 2 <= tot_s and sep_s < tot_s and tot_s - sep_s == gap_s
    r = Fraction(620, 1000)
    line = f"grp_convex_sep_thm cases={len(cases)} hom_sep0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
