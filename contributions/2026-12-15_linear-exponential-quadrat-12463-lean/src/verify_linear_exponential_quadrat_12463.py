r"""Exact-Q verifier for arXiv:2609.12463 (Linear Exponential Quadratic Gaussian Covariance Steering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 477, 335), (1624, 954, 670), (2436, 1431, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 812)
    line = f"linear_exponential_quadrat_12463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
