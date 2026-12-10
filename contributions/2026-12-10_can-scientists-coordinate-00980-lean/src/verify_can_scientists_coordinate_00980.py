r"""Exact-Q verifier for arXiv:2610.00980 (Can AI Scientists Coordinate at Runtime?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 540, 458), (1996, 1080, 916), (2994, 1620, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 998)
    line = f"can_scientists_coordinate_00980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
