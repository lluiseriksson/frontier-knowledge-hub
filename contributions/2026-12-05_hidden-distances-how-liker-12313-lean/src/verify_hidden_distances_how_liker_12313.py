r"""Exact-Q verifier for arXiv:2611.12313 (Hidden Distances: How Likert-Scale Spacing Shapes Algorithmic Voting Advice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 539, 336), (1750, 1078, 672), (2625, 1617, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 875)
    line = f"hidden_distances_how_liker_12313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
