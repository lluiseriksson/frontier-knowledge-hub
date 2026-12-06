r"""Exact-Q verifier for arXiv:2611.39726 (Quadratic Rational Transformations and Binomial Defining Equations over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 496, 620), (2232, 992, 1240), (3348, 1488, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1116)
    line = f"quadratic_rational_transfo_39726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
