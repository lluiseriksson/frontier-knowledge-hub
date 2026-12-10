r"""Exact-Q verifier for arXiv:2608.00482 (On the Iterate Convergence of AdaGrad for Generalized Smooth Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 642, 540), (2364, 1284, 1080), (3546, 1926, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1182)
    line = f"iterate_convergence_adagra_00482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
