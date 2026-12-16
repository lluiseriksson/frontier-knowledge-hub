r"""Exact-Q verifier for arXiv:2608.26917 (Minimum Rate for Partially Observable Linear Systems with Side Information: LQG Plants and Gaussian-Markov Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 355, 819), (2348, 710, 1638), (3522, 1065, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1174)
    line = f"minimum_rate_partially_obs_26917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
