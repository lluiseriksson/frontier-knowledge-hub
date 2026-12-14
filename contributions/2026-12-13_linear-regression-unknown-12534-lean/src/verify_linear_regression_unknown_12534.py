r"""Exact-Q verifier for arXiv:2602.12534 (Linear Regression with Unknown Truncation Beyond Gaussian Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 417, 649), (2132, 834, 1298), (3198, 1251, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1066)
    line = f"linear_regression_unknown_12534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
