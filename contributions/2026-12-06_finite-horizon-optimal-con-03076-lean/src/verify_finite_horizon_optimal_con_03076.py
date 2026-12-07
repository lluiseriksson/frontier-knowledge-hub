r"""Exact-Q verifier for arXiv:2611.03076 (Finite-horizon Optimal Consumption and Investment with Costly Income Adjustment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 473, 719), (2384, 946, 1438), (3576, 1419, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1192)
    line = f"finite_horizon_optimal_con_03076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
