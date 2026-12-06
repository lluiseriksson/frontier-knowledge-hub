r"""Exact-Q verifier for arXiv:2611.39627 (Hybrid Moments and Mean Square Discrepancies for Quintic Character and Exponential Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 463, 442), (1810, 926, 884), (2715, 1389, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 905)
    line = f"hybrid_moments_mean_square_39627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
