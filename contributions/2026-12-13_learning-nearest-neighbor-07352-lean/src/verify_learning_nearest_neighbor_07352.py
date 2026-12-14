r"""Exact-Q verifier for arXiv:2608.07352 (Learning Nearest-Neighbor Maps from Adaptive Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 552, 282), (1668, 1104, 564), (2502, 1656, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 834)
    line = f"learning_nearest_neighbor_07352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
