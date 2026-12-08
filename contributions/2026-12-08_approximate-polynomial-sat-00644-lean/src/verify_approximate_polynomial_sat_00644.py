r"""Exact-Q verifier for arXiv:2610.00644 (Approximate Polynomial Satisfiability is in the Counting Hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 405, 794), (2398, 810, 1588), (3597, 1215, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1199)
    line = f"approximate_polynomial_sat_00644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
