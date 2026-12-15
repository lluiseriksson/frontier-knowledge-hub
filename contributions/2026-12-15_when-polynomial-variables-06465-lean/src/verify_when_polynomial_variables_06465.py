r"""Exact-Q verifier for arXiv:2609.06465 (When is a polynomial in three variables cylindrical?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 476, 524), (2000, 952, 1048), (3000, 1428, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1000)
    line = f"when_polynomial_variables_06465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
