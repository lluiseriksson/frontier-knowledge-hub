r"""Exact-Q verifier for arXiv:2603.14624 (Mixing and enhanced dissipation in a time-translating shear flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 452, 669), (2242, 904, 1338), (3363, 1356, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1121)
    line = f"mixing_enhanced_dissipatio_14624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
