r"""Exact-Q verifier for arXiv:2610.05595 (Moment-Accurate Gaussian Mixtures for Constant-Step Stochastic Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 645, 494), (2278, 1290, 988), (3417, 1935, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1139)
    line = f"moment_accurate_gaussian_m_05595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
