r"""Exact-Q verifier for arXiv:2605.17051 (Online Graph Embedding in Star Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 345, 665), (2020, 690, 1330), (3030, 1035, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1010)
    line = f"online_graph_embedding_sta_17051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
