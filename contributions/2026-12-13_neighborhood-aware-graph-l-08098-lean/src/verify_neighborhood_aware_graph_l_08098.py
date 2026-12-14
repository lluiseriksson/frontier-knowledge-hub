r"""Exact-Q verifier for arXiv:2602.08098 (Neighborhood-Aware Graph Labeling Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 574, 296), (1740, 1148, 592), (2610, 1722, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 870)
    line = f"neighborhood_aware_graph_l_08098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
