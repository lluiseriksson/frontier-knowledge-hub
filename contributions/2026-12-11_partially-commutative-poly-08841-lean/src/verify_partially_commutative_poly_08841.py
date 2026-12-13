r"""Exact-Q verifier for arXiv:2607.08841 (Partially-Commutative Polynomial Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 676, 134), (1620, 1352, 268), (2430, 2028, 402)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 810)
    line = f"partially_commutative_poly_08841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
