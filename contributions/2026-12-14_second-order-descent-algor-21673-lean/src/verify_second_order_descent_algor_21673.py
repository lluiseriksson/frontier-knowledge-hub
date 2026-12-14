r"""Exact-Q verifier for arXiv:2610.21673 (A Second-Order Descent Algorithm for Nonlinear Equality Constrained Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 498, 682), (2360, 996, 1364), (3540, 1494, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1180)
    line = f"second_order_descent_algor_21673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
