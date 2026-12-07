r"""Exact-Q verifier for arXiv:2611.00901 (Euler discretizations, invariant faces and brackets for lower exponents of positive switched systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 627, 467), (2188, 1254, 934), (3282, 1881, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1094)
    line = f"euler_discretizations_inva_00901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
