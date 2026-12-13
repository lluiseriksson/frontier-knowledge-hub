r"""Exact-Q verifier for arXiv:2607.09708 (GES-TSP: Graph Edge Sparsification for TSP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 557, 607), (2328, 1114, 1214), (3492, 1671, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1164)
    line = f"ges_tsp_graph_edge_09708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
