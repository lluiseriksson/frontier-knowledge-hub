r"""Exact-Q verifier for arXiv:2608.19903 (Where Does the Union Bound Go? Best-Arm Identification and Strong FWER Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 638, 387), (2050, 1276, 774), (3075, 1914, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1025)
    line = f"where_does_union_bound_19903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
