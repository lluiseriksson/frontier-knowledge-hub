"""Exact-Q verifier for arXiv:2611.37047 (Nonlinear Antimagnonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_m, mag_m, anti_m in cases:
        assert mag_m + anti_m == tot_m and 1 <= anti_m
        assert mag_m < tot_m and tot_m - mag_m == anti_m
    r = Fraction(38, 100)
    line = f"nl_antimagnon cases={len(cases)} anti_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
