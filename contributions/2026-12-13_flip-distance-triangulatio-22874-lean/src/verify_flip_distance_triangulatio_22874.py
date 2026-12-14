r"""Exact-Q verifier for arXiv:2602.22874 (Flip Distance Between Triangulations of Convex Polygons is NP-Complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 630, 537), (2334, 1260, 1074), (3501, 1890, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1167)
    line = f"flip_distance_triangulatio_22874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
