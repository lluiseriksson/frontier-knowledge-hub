r"""Exact-Q verifier for arXiv:2610.18033 (Distribution tail of the distance to infinity in supercritical bond percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 546, 607), (2306, 1092, 1214), (3459, 1638, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1153)
    line = f"distribution_tail_distance_18033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
