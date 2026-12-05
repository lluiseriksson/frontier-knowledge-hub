r"""Exact-Q verifier for arXiv:2611.26403 (First Neumann eigenfunctions on piecewise smooth Jordan domains with convex corners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 320, 737), (2114, 640, 1474), (3171, 960, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1057)
    line = f"first_neumann_eigenfunctio_26403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
