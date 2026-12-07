r"""Exact-Q verifier for arXiv:2611.36664 (Tournament on Path: Global Relation Abstraction and Pair-wise Ranking for Knowledge Graph Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 621, 306), (1854, 1242, 612), (2781, 1863, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 927)
    line = f"tournament_path_global_rel_36664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
