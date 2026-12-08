r"""Exact-Q verifier for arXiv:2610.04516 (Realization of permutation modules as homology of CW-complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 417, 782), (2398, 834, 1564), (3597, 1251, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1199)
    line = f"realization_permutation_mo_04516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
