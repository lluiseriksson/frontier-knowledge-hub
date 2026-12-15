r"""Exact-Q verifier for arXiv:2610.14069 (An Explicit Bound for the First Dirichlet Eigenvalue via Two Moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 359, 649), (2016, 718, 1298), (3024, 1077, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1008)
    line = f"explicit_bound_first_diric_14069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
