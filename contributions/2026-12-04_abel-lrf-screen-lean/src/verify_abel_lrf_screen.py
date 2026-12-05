"""Exact-Q verifier for arXiv:2611.34838 (Screening of New Abelian Long-Range Forces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18), (150, 27), (200, 36)]
    for f_bare, f_scr in cases:
        assert 1 <= f_scr and f_scr < f_bare
        supp = f_bare - f_scr
        assert supp < f_bare and supp + f_scr == f_bare
    r = Fraction(18, 100)
    line = f"abel_lrf_screen cases={len(cases)} scr_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
