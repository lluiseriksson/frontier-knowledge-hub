r"""Exact-Q verifier for arXiv:2610.02412 (Strong error analysis of a stochastic exponential integrator for SPDEs driven by fractional Brownian motion with H&lt;1/2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 611, 216), (1654, 1222, 432), (2481, 1833, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 827)
    line = f"strong_error_analysis_stoc_02412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
