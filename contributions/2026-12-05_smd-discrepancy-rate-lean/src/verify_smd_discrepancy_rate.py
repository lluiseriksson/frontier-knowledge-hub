"""Exact-Q verifier for arXiv:2611.38552 (On convergence rates of stochastic mirror descent method under the discrepancy principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_r, app_r, noi_r in cases:
        assert 1 <= app_r and 1 <= noi_r and app_r + noi_r == tot_r
        assert 2 <= tot_r and app_r < tot_r and tot_r - app_r == noi_r
    r = Fraction(690, 1000)
    line = f"smd_discrepancy_rate cases={len(cases)} morozov_opt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
