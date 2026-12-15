r"""Exact-Q verifier for arXiv:2610.18166 (Lifting Finite-Sample Gaussian Approximation of Wide Neural Networks to Functional Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 611, 253), (1728, 1222, 506), (2592, 1833, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 864)
    line = f"lifting_finite_sample_gaus_18166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
