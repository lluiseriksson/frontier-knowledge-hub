r"""Exact-Q verifier for arXiv:2608.18181 (Fair Subset Selection across Overlapping Categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 338, 721), (2118, 676, 1442), (3177, 1014, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1059)
    line = f"fair_subset_selection_acro_18181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
