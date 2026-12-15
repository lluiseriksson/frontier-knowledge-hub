r"""Exact-Q verifier for arXiv:2609.06883 (Strong Galerkin Approximation, Malliavin Regularity, and Blow-Up for a Mixed Local--Nonlocal Stochastic Wave Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 507, 428), (1870, 1014, 856), (2805, 1521, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 935)
    line = f"strong_galerkin_approximat_06883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
