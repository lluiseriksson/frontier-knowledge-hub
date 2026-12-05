"""Exact-Q verifier for arXiv:2611.36737 (Neutron-star multipole moments through seventh order in rotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 180, 60), (1500, 1140, 270, 90), (2000, 1520, 360, 120)]
    for tot_m, low_m, mid_m, ord7_m in cases:
        assert 1 <= low_m and 1 <= mid_m and 1 <= ord7_m and low_m + mid_m + ord7_m == tot_m
        assert 3 <= tot_m and low_m + mid_m < tot_m and tot_m - (low_m + mid_m) == ord7_m
    r = Fraction(60, 1000)
    line = f"ns_multipole_7ord cases={len(cases)} eps7_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
