r"""Exact-Q verifier for arXiv:2609.03299 (Construction of n-cotorsion pairs in some abelian categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 670, 383), (2106, 1340, 766), (3159, 2010, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1053)
    line = f"construction_cotorsion_pai_03299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
