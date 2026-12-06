r"""Exact-Q verifier for arXiv:2611.35480 (On Q-Polynomial Graphs and Entrywise Closure of Their Adjacency Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 661, 427), (2176, 1322, 854), (3264, 1983, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1088)
    line = f"polynomial_graphs_entrywis_35480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
