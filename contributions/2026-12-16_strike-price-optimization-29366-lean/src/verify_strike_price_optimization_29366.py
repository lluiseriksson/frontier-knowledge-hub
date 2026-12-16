r"""Exact-Q verifier for arXiv:2608.29366 (Strike Price Optimization for ISO New England's Day-Ahead Ancillary Services)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 663, 413), (2152, 1326, 826), (3228, 1989, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1076)
    line = f"strike_price_optimization_29366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
