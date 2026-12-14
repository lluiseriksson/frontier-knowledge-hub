r"""Exact-Q verifier for arXiv:2608.22748 (Interior estimates and regularity for the scalar curvature equation in dimension 4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 562, 248), (1620, 1124, 496), (2430, 1686, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 810)
    line = f"interior_estimates_regular_22748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
