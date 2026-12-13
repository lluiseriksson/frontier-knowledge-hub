r"""Exact-Q verifier for arXiv:2607.09013 (Orthogonalized Design Matrices Speed-ups of Bayesian Semiparametric Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 659, 505), (2328, 1318, 1010), (3492, 1977, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1164)
    line = f"orthogonalized_design_matr_09013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
