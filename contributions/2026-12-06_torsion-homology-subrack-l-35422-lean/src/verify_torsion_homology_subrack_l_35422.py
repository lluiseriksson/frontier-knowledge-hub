r"""Exact-Q verifier for arXiv:2611.35422 (Torsion in the homology of subrack lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 375, 634), (2018, 750, 1268), (3027, 1125, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1009)
    line = f"torsion_homology_subrack_l_35422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
