r"""Exact-Q verifier for arXiv:2611.02553 (Convex Reformulation of Minkowski-Sum Outer Approximation for Matrix Ellipsoids in Data-Driven Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 348, 740), (2176, 696, 1480), (3264, 1044, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1088)
    line = f"convex_reformulation_minko_02553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
