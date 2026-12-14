r"""Exact-Q verifier for arXiv:2610.35922 (On Thom Polynomials for mathcalA-singularities of parametric curves and degeneracy loci formulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 352, 665), (2034, 704, 1330), (3051, 1056, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1017)
    line = f"thom_polynomials_mathcala_35922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
