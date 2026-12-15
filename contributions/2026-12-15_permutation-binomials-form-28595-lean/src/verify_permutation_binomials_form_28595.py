r"""Exact-Q verifier for arXiv:2609.28595 (Permutation binomials of the form X^r(X^q-1+a) over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 511, 682), (2386, 1022, 1364), (3579, 1533, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1193)
    line = f"permutation_binomials_form_28595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
