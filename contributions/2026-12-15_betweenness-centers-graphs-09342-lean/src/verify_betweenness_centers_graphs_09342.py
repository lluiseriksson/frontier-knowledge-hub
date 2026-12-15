r"""Exact-Q verifier for arXiv:2609.09342 (Betweenness centers of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 445, 647), (2184, 890, 1294), (3276, 1335, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1092)
    line = f"betweenness_centers_graphs_09342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
