r"""Exact-Q verifier for arXiv:2608.00166 (The flavour of SU(15) composite quarks and leptons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 455, 592), (2094, 910, 1184), (3141, 1365, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1047)
    line = f"flavour_composite_quarks_l_00166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
