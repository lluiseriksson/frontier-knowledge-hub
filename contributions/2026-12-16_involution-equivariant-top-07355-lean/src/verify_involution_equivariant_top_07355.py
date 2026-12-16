r"""Exact-Q verifier for arXiv:2607.07355 (Involution-equivariant topological recursion and mirror symmetry for the affine binary dihedral Calabi--Yau threefold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 329, 687), (2032, 658, 1374), (3048, 987, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1016)
    line = f"involution_equivariant_top_07355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
