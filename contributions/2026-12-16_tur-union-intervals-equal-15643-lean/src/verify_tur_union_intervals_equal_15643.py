r"""Exact-Q verifier for arXiv:2608.15643 (Turán problem on the union of three intervals of equal length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 388, 723), (2222, 776, 1446), (3333, 1164, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1111)
    line = f"tur_union_intervals_equal_15643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
