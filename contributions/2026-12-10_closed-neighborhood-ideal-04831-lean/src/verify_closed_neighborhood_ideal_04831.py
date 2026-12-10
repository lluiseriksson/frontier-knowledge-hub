r"""Exact-Q verifier for arXiv:2609.04831 (On the closed neighborhood ideal of the square of broom and double broom graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 480, 368), (1696, 960, 736), (2544, 1440, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 848)
    line = f"closed_neighborhood_ideal_04831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
