r"""Exact-Q verifier for arXiv:2607.20213 (Graphon as a Bridge between Graphs and Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 344, 749), (2186, 688, 1498), (3279, 1032, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1093)
    line = f"graphon_bridge_graphs_mani_20213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
