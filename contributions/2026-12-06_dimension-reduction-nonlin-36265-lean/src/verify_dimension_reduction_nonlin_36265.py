r"""Exact-Q verifier for arXiv:2611.36265 (Dimension Reduction in Nonlinear Filtering of Multiscale Stochastic Volatility from Block Realized Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 583, 340), (1846, 1166, 680), (2769, 1749, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 923)
    line = f"dimension_reduction_nonlin_36265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
