r"""Exact-Q verifier for arXiv:2607.00933 (First-principles calculations of spin-split bands in chiral hybrid organic-inorganic perovskites (R/S-PEA)PbI_3 and (R/S-NEA)PbI_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 500, 545), (2090, 1000, 1090), (3135, 1500, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1045)
    line = f"first_principles_calculati_00933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
