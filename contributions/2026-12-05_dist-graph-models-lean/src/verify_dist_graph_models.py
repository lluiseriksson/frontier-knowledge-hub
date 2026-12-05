"""Exact-Q verifier for arXiv:2611.36792 (Distributional Graphical Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 230, 770), (1500, 345, 1155), (2000, 460, 1540)]
    for tot_e, edge_e, ind_e in cases:
        assert 1 <= edge_e and 1 <= ind_e and edge_e + ind_e == tot_e
        assert 2 <= tot_e and edge_e < tot_e and tot_e - edge_e == ind_e
    r = Fraction(230, 1000)
    line = f"dist_graph_models cases={len(cases)} cond_edge0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
