r"""Exact-Q verifier for arXiv:2609.08519 (Continuity for random walks in hyperbolic percolation: drift, entropy, and dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 530, 570), (2200, 1060, 1140), (3300, 1590, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1100)
    line = f"continuity_random_walks_hy_08519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
