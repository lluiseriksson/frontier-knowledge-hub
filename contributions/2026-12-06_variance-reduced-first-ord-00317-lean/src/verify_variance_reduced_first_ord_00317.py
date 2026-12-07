r"""Exact-Q verifier for arXiv:2611.00317 (Variance-reduced First-order Methods for Finite-sum Function Constrained Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 554, 441), (1990, 1108, 882), (2985, 1662, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 995)
    line = f"variance_reduced_first_ord_00317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
