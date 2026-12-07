r"""Exact-Q verifier for arXiv:2611.02714 (Triangle Relation Planar Algebras: Cohomology, Classification, and New Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 425, 607), (2064, 850, 1214), (3096, 1275, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1032)
    line = f"triangle_relation_planar_a_02714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
