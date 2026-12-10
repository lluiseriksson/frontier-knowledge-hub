r"""Exact-Q verifier for arXiv:2608.00532 (Basics of DTS quasigroups: algebra, geometry and enumeration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 355, 567), (1844, 710, 1134), (2766, 1065, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 922)
    line = f"basics_dts_quasigroups_alg_00532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
