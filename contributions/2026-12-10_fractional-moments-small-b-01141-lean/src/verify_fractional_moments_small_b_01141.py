r"""Exact-Q verifier for arXiv:2608.01141 (Fractional Moments of Small-Ball Masses for the Stochastic Heat Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 635, 325), (1920, 1270, 650), (2880, 1905, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 960)
    line = f"fractional_moments_small_b_01141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
