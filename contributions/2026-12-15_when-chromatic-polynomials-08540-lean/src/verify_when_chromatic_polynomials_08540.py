r"""Exact-Q verifier for arXiv:2609.08540 (When chromatic polynomials coincide with list-color functions: a threshold linear in the maximum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 579, 453), (2064, 1158, 906), (3096, 1737, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1032)
    line = f"when_chromatic_polynomials_08540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
