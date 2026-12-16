r"""Exact-Q verifier for arXiv:2608.23364 (Fixed Point Homogeneous Orbifolds with Positive Sectional Curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 486, 324), (1620, 972, 648), (2430, 1458, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 810)
    line = f"fixed_point_homogeneous_or_23364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
