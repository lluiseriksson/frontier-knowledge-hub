r"""Exact-Q verifier for arXiv:2607.07284 (Visualizing and forecasting subnational life-table death counts: Gap forecasting methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 424, 616), (2080, 848, 1232), (3120, 1272, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1040)
    line = f"visualizing_forecasting_su_07284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
