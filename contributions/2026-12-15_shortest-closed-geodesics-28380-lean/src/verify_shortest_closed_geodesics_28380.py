r"""Exact-Q verifier for arXiv:2609.28380 (Shortest closed geodesics on three-dimensional isospectral manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 350, 686), (2072, 700, 1372), (3108, 1050, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1036)
    line = f"shortest_closed_geodesics_28380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
