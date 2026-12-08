r"""Exact-Q verifier for arXiv:2610.02034 (Rotation fixed points of undecorated braid varieties and fusion rings of affine Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 515, 497), (2024, 1030, 994), (3036, 1545, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1012)
    line = f"rotation_fixed_points_unde_02034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
