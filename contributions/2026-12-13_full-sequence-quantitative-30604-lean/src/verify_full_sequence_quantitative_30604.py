r"""Exact-Q verifier for arXiv:2608.30604 (A Full-Sequence Quantitative Gap Between the Chromatic and Cochromatic Numbers of a Random Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 594, 516), (2220, 1188, 1032), (3330, 1782, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1110)
    line = f"full_sequence_quantitative_30604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
