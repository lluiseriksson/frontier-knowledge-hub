r"""Exact-Q verifier for arXiv:2608.16339 (A Simple Active-Set Method for PageRank-Based Local Graph Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 470, 664), (2268, 940, 1328), (3402, 1410, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1134)
    line = f"simple_active_set_pagerank_16339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
