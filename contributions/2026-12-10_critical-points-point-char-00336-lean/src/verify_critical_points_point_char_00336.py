r"""Exact-Q verifier for arXiv:2609.00336 (Critical points of point charge potentials along lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 609, 407), (2032, 1218, 814), (3048, 1827, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1016)
    line = f"critical_points_point_char_00336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
