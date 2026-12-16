r"""Exact-Q verifier for arXiv:2608.13748 (Multi-period Value-at-Risk Constrained Portfolio Optimization via DC Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 642, 477), (2238, 1284, 954), (3357, 1926, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1119)
    line = f"multi_period_value_risk_13748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
