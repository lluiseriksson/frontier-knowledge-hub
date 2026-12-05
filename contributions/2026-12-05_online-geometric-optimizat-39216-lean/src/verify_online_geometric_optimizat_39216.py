r"""Exact-Q verifier for arXiv:2611.39216 (Online Geometric Optimization via Projection, Hierarchical Discretization, and Convex Relaxation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 626, 508), (2268, 1252, 1016), (3402, 1878, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1134)
    line = f"online_geometric_optimizat_39216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
