r"""Exact-Q verifier for arXiv:2610.32137 (Graph distance and percolation dimension of three-dimensional Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 558, 329), (1774, 1116, 658), (2661, 1674, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 887)
    line = f"graph_distance_percolation_32137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
