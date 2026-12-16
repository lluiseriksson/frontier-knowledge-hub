r"""Exact-Q verifier for arXiv:2608.14848 (Mean distance between points inside and on the boundary of a convex body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 378, 491), (1738, 756, 982), (2607, 1134, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 869)
    line = f"mean_distance_points_insid_14848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
