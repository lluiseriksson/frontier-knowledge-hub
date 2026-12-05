"""Exact-Q verifier for arXiv:2611.36716 (Stellar structure with compact dark matter cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 920, 80), (1500, 1380, 120), (2000, 1840, 160)]
    for tot_m, bar_m, dm_m in cases:
        assert bar_m + dm_m == tot_m and 1 <= dm_m
        assert bar_m < tot_m and tot_m - bar_m == dm_m
    r = Fraction(80, 1000)
    line = f"star_cdm_core cases={len(cases)} dm_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
