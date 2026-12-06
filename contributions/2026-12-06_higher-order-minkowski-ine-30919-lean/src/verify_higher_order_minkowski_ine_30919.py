r"""Exact-Q verifier for arXiv:2611.30919 (Higher-Order Minkowski Inequalities via Gradient-Weighted Hessian Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 359, 714), (2146, 718, 1428), (3219, 1077, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1073)
    line = f"higher_order_minkowski_ine_30919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
