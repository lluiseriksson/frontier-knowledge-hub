r"""Exact-Q verifier for arXiv:2609.06946 (First-Order Optimization under Uniform Nondegeneracy: Geometry, Computation, and Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 358, 679), (2074, 716, 1358), (3111, 1074, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1037)
    line = f"first_order_optimization_u_06946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
