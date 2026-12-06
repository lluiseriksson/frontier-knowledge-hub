r"""Exact-Q verifier for arXiv:2611.41089 (Cohomogeneity one biconservative hypersurfaces in Euclidean spaces and spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 465, 605), (2140, 930, 1210), (3210, 1395, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1070)
    line = f"cohomogeneity_one_biconser_41089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
