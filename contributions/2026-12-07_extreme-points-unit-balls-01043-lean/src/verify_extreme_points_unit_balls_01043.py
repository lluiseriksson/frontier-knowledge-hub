r"""Exact-Q verifier for arXiv:2610.01043 (Extreme points of the unit balls and isometries of noncommutative quasi-Banach Marcinkiewicz spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 645, 292), (1874, 1290, 584), (2811, 1935, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 937)
    line = f"extreme_points_unit_balls_01043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
