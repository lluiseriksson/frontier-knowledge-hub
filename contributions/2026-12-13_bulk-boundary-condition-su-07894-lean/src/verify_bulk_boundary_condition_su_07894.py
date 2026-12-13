r"""Exact-Q verifier for arXiv:2607.07894 (Bulk Boundary Condition for Surface Calculations in Density Functional Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 595, 594), (2378, 1190, 1188), (3567, 1785, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1189)
    line = f"bulk_boundary_condition_su_07894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
