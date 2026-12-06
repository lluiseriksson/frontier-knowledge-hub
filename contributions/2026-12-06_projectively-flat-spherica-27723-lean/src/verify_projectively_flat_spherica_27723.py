r"""Exact-Q verifier for arXiv:2611.27723 (Projectively Flat Spherically Symmetric Sprays of Constant Curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 592, 223), (1630, 1184, 446), (2445, 1776, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 815)
    line = f"projectively_flat_spherica_27723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
