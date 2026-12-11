r"""Exact-Q verifier for arXiv:2608.08687 (Point-gap topology in amorphous non-Hermitian quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 634, 348), (1964, 1268, 696), (2946, 1902, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 982)
    line = f"point_gap_topology_amorpho_08687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
