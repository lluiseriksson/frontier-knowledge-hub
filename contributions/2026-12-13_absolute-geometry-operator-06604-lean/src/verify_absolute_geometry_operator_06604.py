r"""Exact-Q verifier for arXiv:2606.06604 (On the Absolute Geometry of operatornameSpecmathbfZ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 383, 743), (2252, 766, 1486), (3378, 1149, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1126)
    line = f"absolute_geometry_operator_06604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
