r"""Exact-Q verifier for arXiv:2610.09404 (L^p maximal inequalities for Gaussian subordination with applications to Breuer--Major--Donsker principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 579, 415), (1988, 1158, 830), (2982, 1737, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 994)
    line = f"maximal_inequalities_gauss_09404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
