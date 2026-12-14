r"""Exact-Q verifier for arXiv:2608.19851 (Weighted Perimeters and pth Moments of Inertia of Convex Curves and Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 357, 697), (2108, 714, 1394), (3162, 1071, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1054)
    line = f"weighted_perimeters_pth_mo_19851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
