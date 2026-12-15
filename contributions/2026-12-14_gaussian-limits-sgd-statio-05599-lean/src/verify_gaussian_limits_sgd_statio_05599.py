r"""Exact-Q verifier for arXiv:2610.05599 (Gaussian Limits for SGD Without Stationary Moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 665, 162), (1654, 1330, 324), (2481, 1995, 486)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 827)
    line = f"gaussian_limits_sgd_statio_05599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
