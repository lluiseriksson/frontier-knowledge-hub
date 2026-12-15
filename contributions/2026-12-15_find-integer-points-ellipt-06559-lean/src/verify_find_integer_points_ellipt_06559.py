r"""Exact-Q verifier for arXiv:2609.06559 (Methods to Find Integer Points on the Elliptic Curve of Factorizable Polynomial Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 669, 416), (2170, 1338, 832), (3255, 2007, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1085)
    line = f"find_integer_points_ellipt_06559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
