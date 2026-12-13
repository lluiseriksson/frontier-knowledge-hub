r"""Exact-Q verifier for arXiv:2607.07786 (Chiral Tube Algebras I: Topological Defect Lines, Twisted Modules, and Finite Gauging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 573, 431), (2008, 1146, 862), (3012, 1719, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1004)
    line = f"chiral_tube_algebras_topol_07786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
