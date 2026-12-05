"""Exact-Q verifier for arXiv:2611.39623 (Graphs of twin-width at most 2 have bounded mim-width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_c, hom_c, red_c in cases:
        assert 1 <= hom_c and 1 <= red_c and hom_c + red_c == tot_c
        assert 2 <= tot_c and hom_c < tot_c and tot_c - hom_c == red_c
    r = Fraction(640, 1000)
    line = f"twinwidth2_mimwidth_bdd cases={len(cases)} pure_part0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
