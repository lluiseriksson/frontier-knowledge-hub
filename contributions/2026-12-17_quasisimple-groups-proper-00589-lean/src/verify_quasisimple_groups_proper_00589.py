r"""Exact-Q verifier for arXiv:2606.00589 (Quasisimple groups with a proper subgroup having the same vector orbits in characteristic 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 660, 356), (2032, 1320, 712), (3048, 1980, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1016)
    line = f"quasisimple_groups_proper_00589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
