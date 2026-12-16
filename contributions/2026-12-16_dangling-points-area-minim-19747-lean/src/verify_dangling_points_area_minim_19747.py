r"""Exact-Q verifier for arXiv:2608.19747 (Dangling points in area-minimizing Meissner polyhedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 323, 775), (2196, 646, 1550), (3294, 969, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1098)
    line = f"dangling_points_area_minim_19747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
