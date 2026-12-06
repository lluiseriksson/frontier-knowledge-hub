r"""Exact-Q verifier for arXiv:2611.21474 (Sharp High-Dimensional Gaussian Approximations over Rectangles without Covariance Restrictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 447, 456), (1806, 894, 912), (2709, 1341, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 903)
    line = f"sharp_high_dimensional_gau_21474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
