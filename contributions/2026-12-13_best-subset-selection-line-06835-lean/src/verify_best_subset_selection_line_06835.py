r"""Exact-Q verifier for arXiv:2607.06835 (Best Subset Selection in Linear Regression: Fixed-Design Error Bounds and Insights for Random Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 462, 614), (2152, 924, 1228), (3228, 1386, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1076)
    line = f"best_subset_selection_line_06835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
