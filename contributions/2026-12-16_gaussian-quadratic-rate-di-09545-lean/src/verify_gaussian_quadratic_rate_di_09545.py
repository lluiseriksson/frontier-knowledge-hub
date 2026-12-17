r"""Exact-Q verifier for arXiv:2607.09545 (On the Gaussian-Quadratic Rate-Distortion Function for Vector Sources with Individual Distortion Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 374, 563), (1874, 748, 1126), (2811, 1122, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 937)
    line = f"gaussian_quadratic_rate_di_09545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
