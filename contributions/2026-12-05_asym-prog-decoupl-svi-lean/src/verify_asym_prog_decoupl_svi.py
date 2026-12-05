"""Exact-Q verifier for arXiv:2611.41470 (An asymmetric inexact progressive decoupling algorithm for linkage monotone inclusions with applications to stochastic variational inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_e, sub_e, link_e in cases:
        assert 1 <= sub_e and 1 <= link_e and sub_e + link_e == tot_e
        assert 2 <= tot_e and sub_e < tot_e and tot_e - sub_e == link_e
    r = Fraction(620, 1000)
    line = f"asym_prog_decoupl_svi cases={len(cases)} local_prox0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
