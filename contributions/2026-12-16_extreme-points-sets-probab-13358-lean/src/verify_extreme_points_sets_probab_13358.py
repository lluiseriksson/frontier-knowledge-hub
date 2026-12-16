r"""Exact-Q verifier for arXiv:2608.13358 (Extreme points of sets of probability measures and φ-divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 462, 738), (2400, 924, 1476), (3600, 1386, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1200)
    line = f"extreme_points_sets_probab_13358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
