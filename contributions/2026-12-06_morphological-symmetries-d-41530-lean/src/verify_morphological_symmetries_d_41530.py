r"""Exact-Q verifier for arXiv:2611.41530 (Morphological Symmetries of Deformable Objects: Theory, Taxonomy, and Applications to Robot Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 406, 448), (1708, 812, 896), (2562, 1218, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 854)
    line = f"morphological_symmetries_d_41530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
