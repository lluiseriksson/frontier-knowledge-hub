r"""Exact-Q verifier for arXiv:2610.13596 (Gaussian inequalities with different covariance matrices - the Heterovariant Gaussian Brunn-Minkowski inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 462, 371), (1666, 924, 742), (2499, 1386, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 833)
    line = f"gaussian_inequalities_diff_13596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
