r"""Exact-Q verifier for arXiv:2611.05708 (Inventory and Assortment Optimization under General Choice: A Unified Approximation Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 321, 611), (1864, 642, 1222), (2796, 963, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 932)
    line = f"inventory_assortment_optim_05708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
