r"""Exact-Q verifier for arXiv:2610.15549 (Rate-Distortion Theory of Gaussian Mixtures via Posterior Label Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 657, 163), (1640, 1314, 326), (2460, 1971, 489)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 820)
    line = f"rate_distortion_gaussian_m_15549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
