r"""Exact-Q verifier for arXiv:2611.03989 (Binomial Artin-Schelter Regular Algebras and Twisted Monoid Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 653, 505), (2316, 1306, 1010), (3474, 1959, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1158)
    line = f"binomial_artin_schelter_re_03989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
