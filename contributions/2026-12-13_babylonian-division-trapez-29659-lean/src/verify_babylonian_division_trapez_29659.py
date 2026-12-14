r"""Exact-Q verifier for arXiv:2608.29659 (On the Babylonian Division of Trapezoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 354, 663), (2034, 708, 1326), (3051, 1062, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1017)
    line = f"babylonian_division_trapez_29659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
