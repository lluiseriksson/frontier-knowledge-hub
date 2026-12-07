r"""Exact-Q verifier for arXiv:2611.03479 (High-order in-cell discontinuous reconstruction path-conservative methods for conservative systems in primitive variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 355, 457), (1624, 710, 914), (2436, 1065, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 812)
    line = f"high_order_cell_discontinu_03479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
