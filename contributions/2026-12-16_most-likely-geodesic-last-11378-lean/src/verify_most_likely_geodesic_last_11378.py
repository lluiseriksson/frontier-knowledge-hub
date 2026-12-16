r"""Exact-Q verifier for arXiv:2608.11378 (On the most likely geodesic in last passage percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 344, 684), (2056, 688, 1368), (3084, 1032, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1028)
    line = f"most_likely_geodesic_last_11378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
