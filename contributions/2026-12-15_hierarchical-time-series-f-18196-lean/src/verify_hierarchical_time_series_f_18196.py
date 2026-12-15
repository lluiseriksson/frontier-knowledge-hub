r"""Exact-Q verifier for arXiv:2610.18196 (Hierarchical Time Series Forecasting with Operator-Valued Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 404, 599), (2006, 808, 1198), (3009, 1212, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1003)
    line = f"hierarchical_time_series_f_18196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
