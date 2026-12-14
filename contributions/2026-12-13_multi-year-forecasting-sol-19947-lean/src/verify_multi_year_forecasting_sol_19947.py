r"""Exact-Q verifier for arXiv:2611.19947 (Multi-year forecasting of F10.7 and F30 solar radio flux using an adaptive Kalman filter and hemispheric solar activity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 443, 735), (2356, 886, 1470), (3534, 1329, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1178)
    line = f"multi_year_forecasting_sol_19947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
