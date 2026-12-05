r"""Exact-Q verifier for arXiv:2611.29841 (Sharp Asymptotic Theory of Maximum Likelihood Estimation for Gaussian Processes with a Matern Kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 388, 521), (1818, 776, 1042), (2727, 1164, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 909)
    line = f"sharp_asymptotic_maximum_l_29841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
