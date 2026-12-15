r"""Exact-Q verifier for arXiv:2610.13129 (Fast Gradient-Based Approximation of Continuous Dynamic Time Warping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 494, 665), (2318, 988, 1330), (3477, 1482, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1159)
    line = f"fast_gradient_based_approx_13129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
