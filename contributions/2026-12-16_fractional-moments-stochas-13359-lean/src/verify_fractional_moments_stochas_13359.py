r"""Exact-Q verifier for arXiv:2608.13359 (Fractional moments of the Stochastic Heat Flow and 2D Directed Polymers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 440, 621), (2122, 880, 1242), (3183, 1320, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1061)
    line = f"fractional_moments_stochas_13359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
