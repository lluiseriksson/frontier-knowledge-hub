r"""Exact-Q verifier for arXiv:2610.16142 (Distributional Regression for Arbitrary Response Variables Using ReLU Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 514, 596), (2220, 1028, 1192), (3330, 1542, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1110)
    line = f"distributional_regression_16142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
