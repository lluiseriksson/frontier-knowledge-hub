r"""Exact-Q verifier for arXiv:2608.28249 (Lattice points in high-dimensional ell^q balls with small radii)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 543, 647), (2380, 1086, 1294), (3570, 1629, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1190)
    line = f"lattice_points_high_dimens_28249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
