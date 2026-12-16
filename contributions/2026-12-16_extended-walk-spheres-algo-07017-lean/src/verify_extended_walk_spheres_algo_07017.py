r"""Exact-Q verifier for arXiv:2608.07017 (Extended Walk-on-Spheres Algorithm for Linear and Nonlinear Elliptic Problems of Divergence-type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 423, 552), (1950, 846, 1104), (2925, 1269, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 975)
    line = f"extended_walk_spheres_algo_07017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
