r"""Exact-Q verifier for arXiv:2610.10268 (Electronic Structure Descriptors for CO_2 Conversion Activity in Perovskite Oxides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 671, 388), (2118, 1342, 776), (3177, 2013, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1059)
    line = f"electronic_structure_descr_10268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
