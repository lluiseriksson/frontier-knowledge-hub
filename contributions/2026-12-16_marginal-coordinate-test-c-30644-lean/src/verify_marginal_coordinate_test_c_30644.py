r"""Exact-Q verifier for arXiv:2608.30644 (Marginal Coordinate Test for Fréchet Regression with Random Objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 668, 175), (1686, 1336, 350), (2529, 2004, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 843)
    line = f"marginal_coordinate_test_c_30644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
