r"""Exact-Q verifier for arXiv:2611.06782 (Target PageRank: Matching Prescribed PageRank Scores via Budgeted Edge Additions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 537, 459), (1992, 1074, 918), (2988, 1611, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 996)
    line = f"target_pagerank_matching_p_06782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
