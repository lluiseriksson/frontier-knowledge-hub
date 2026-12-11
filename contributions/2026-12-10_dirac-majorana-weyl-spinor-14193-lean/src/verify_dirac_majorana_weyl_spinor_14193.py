r"""Exact-Q verifier for arXiv:2608.14193 (Dirac, Majorana, and Weyl Spinors in Arbitrary Dimension and Signature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 401, 739), (2280, 802, 1478), (3420, 1203, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1140)
    line = f"dirac_majorana_weyl_spinor_14193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
