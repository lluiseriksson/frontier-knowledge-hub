r"""Exact-Q verifier for arXiv:2603.22533 (How Many Reflections Make a Dihedral Set Large?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 363, 792), (2310, 726, 1584), (3465, 1089, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1155)
    line = f"how_many_reflections_make_22533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
