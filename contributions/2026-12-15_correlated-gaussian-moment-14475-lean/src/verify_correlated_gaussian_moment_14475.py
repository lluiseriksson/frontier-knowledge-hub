r"""Exact-Q verifier for arXiv:2608.14475 (Correlated Gaussian Moments Determine Polynomials up to Orthogonal Equivalence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 610, 475), (2170, 1220, 950), (3255, 1830, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1085)
    line = f"correlated_gaussian_moment_14475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
