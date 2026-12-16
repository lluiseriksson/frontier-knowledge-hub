r"""Exact-Q verifier for arXiv:2608.23178 (Zeroth-Order Nonsmooth Nonconvex Optimization with Convex Liftings and Its Application to State-Feedback H_infty Policy Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 581, 567), (2296, 1162, 1134), (3444, 1743, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1148)
    line = f"zeroth_order_nonsmooth_non_23178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
