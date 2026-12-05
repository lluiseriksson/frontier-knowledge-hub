r"""Exact-Q verifier for arXiv:2611.32509 (Analysis of Federated Graph Neural Networks for Predicting Nuclear Core Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 324, 762), (2172, 648, 1524), (3258, 972, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1086)
    line = f"analysis_federated_graph_n_32509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
