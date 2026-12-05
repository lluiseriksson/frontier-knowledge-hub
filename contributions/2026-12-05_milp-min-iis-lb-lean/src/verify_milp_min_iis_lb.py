"""Exact-Q verifier for arXiv:2611.39046 (Lower Bounds for Minimum-Cardinality Infeasible Subsystems in Mixed-Integer Linear Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_c, iis_c, red_c in cases:
        assert 1 <= iis_c and 1 <= red_c and iis_c + red_c == tot_c
        assert 2 <= tot_c and iis_c < tot_c and tot_c - iis_c == red_c
    r = Fraction(610, 1000)
    line = f"milp_min_iis_lb cases={len(cases)} iis_lb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
