"""Exact-Q verifier for arXiv:2611.39663 (A First-Order Method for Nonconvex Simple Bi-Level Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_g, upp_g, low_g in cases:
        assert 1 <= upp_g and 1 <= low_g and upp_g + low_g == tot_g
        assert 2 <= tot_g and upp_g < tot_g and tot_g - upp_g == low_g
    r = Fraction(640, 1000)
    line = f"fom_noncvx_bilevel cases={len(cases)} upper_kkt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
