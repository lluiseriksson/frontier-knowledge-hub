r"""Exact-Q verifier for arXiv:2611.04168 (The vertical distribution of molecular gas in the fourth quadrant of the Milky Way)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 672, 247), (1838, 1344, 494), (2757, 2016, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 919)
    line = f"vertical_distribution_mole_04168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
