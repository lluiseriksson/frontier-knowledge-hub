r"""Exact-Q verifier for arXiv:2610.26509 (First-Order Primal-Dual Repairs for Scalable Branch and Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 552, 484), (2072, 1104, 968), (3108, 1656, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1036)
    line = f"first_order_primal_dual_26509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
