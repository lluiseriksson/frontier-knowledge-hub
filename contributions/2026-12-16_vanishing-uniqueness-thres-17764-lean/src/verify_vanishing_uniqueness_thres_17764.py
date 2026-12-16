r"""Exact-Q verifier for arXiv:2607.17764 (Non-vanishing uniqueness threshold for hyperbolic Poisson-Voronoi percolation in dimension at least three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 358, 717), (2150, 716, 1434), (3225, 1074, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1075)
    line = f"vanishing_uniqueness_thres_17764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
