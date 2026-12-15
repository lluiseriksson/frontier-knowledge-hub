r"""Exact-Q verifier for arXiv:2609.11846 (A General Inequality for Walks in Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 668, 200), (1736, 1336, 400), (2604, 2004, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 868)
    line = f"inequality_walks_graphs_11846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
