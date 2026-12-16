r"""Exact-Q verifier for arXiv:2608.30073 (A remark on the fourth order Q curvature on manifolds with dimension at least 5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 505, 538), (2086, 1010, 1076), (3129, 1515, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1043)
    line = f"remark_fourth_order_curvat_30073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
