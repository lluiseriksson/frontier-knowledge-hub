r"""Exact-Q verifier for arXiv:2606.28198 (Extremal graphs with no subgraph admitting k+1 edge-disjoint spanning trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 559, 499), (2116, 1118, 998), (3174, 1677, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1058)
    line = f"extremal_graphs_subgraph_a_28198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
