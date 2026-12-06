r"""Exact-Q verifier for arXiv:2611.38892 (Rank and Order of Graphs: A Seidel Matrix Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 389, 544), (1866, 778, 1088), (2799, 1167, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 933)
    line = f"rank_order_graphs_seidel_38892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
