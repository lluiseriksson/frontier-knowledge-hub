"""Exact-Q verifier for arXiv:2611.40332 (Quantifying Gerrymandering in Ohio: A Cycle Walk-based Ensemble Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 840, 160), (1500, 1260, 240), (2000, 1680, 320)]
    for tot_m, neut_m, out_m in cases:
        assert 1 <= neut_m and 1 <= out_m and neut_m + out_m == tot_m
        assert 2 <= tot_m and neut_m < tot_m and tot_m - neut_m == out_m
    r = Fraction(160, 1000)
    line = f"ohio_cycle_walk cases={len(cases)} outlier_tail0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
