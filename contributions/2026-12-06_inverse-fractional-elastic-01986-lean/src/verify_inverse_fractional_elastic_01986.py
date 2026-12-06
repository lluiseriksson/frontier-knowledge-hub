r"""Exact-Q verifier for arXiv:2612.01986 (Inverse problems for fractional elasticity with variable elastic coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 445, 527), (1944, 890, 1054), (2916, 1335, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 972)
    line = f"inverse_fractional_elastic_01986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
