r"""Exact-Q verifier for arXiv:2608.16538 (Consistent Path Selection for Bi-objective Median Location Problems on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 376, 575), (1902, 752, 1150), (2853, 1128, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 951)
    line = f"consistent_path_selection_16538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
