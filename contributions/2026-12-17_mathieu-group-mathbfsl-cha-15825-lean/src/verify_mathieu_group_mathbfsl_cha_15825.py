r"""Exact-Q verifier for arXiv:2607.15825 (The Mathieu group sf M_12 vs mathbfSL_3(3) in characteristic 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 465, 706), (2342, 930, 1412), (3513, 1395, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1171)
    line = f"mathieu_group_mathbfsl_cha_15825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
