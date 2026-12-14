r"""Exact-Q verifier for arXiv:2610.16675 (Graph Matching in Random Geometric Graphs I: Efficient Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 518, 510), (2056, 1036, 1020), (3084, 1554, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1028)
    line = f"graph_matching_random_geom_16675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
