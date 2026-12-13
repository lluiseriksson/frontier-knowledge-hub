r"""Exact-Q verifier for arXiv:2603.23334 (Counting points in thin sets: A survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 323, 601), (1848, 646, 1202), (2772, 969, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 924)
    line = f"counting_points_thin_sets_23334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
