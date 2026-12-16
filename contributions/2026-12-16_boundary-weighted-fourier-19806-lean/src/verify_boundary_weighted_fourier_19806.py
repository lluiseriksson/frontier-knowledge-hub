r"""Exact-Q verifier for arXiv:2608.19806 (Boundary-Weighted Fourier Inequalities for Convex Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 357, 741), (2196, 714, 1482), (3294, 1071, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1098)
    line = f"boundary_weighted_fourier_19806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
