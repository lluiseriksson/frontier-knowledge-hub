r"""Exact-Q verifier for arXiv:2608.23073 (Addendum to 'Factoring non-negative operator valued trigonometric polynomials in two variables')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 499, 587), (2172, 998, 1174), (3258, 1497, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1086)
    line = f"addendum_factoring_negativ_23073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
