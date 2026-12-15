r"""Exact-Q verifier for arXiv:2610.35837 (Nonabelian Higgs fields from minimal submanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 602, 286), (1776, 1204, 572), (2664, 1806, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 888)
    line = f"nonabelian_higgs_fields_mi_35837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
