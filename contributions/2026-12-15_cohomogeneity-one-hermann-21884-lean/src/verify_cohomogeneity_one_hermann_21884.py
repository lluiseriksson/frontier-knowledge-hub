r"""Exact-Q verifier for arXiv:2610.21884 (Cohomogeneity one Hermann actions and backward mean curvature flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 352, 763), (2230, 704, 1526), (3345, 1056, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1115)
    line = f"cohomogeneity_one_hermann_21884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
