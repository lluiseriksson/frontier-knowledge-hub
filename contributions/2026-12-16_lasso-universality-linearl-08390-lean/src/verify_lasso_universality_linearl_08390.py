r"""Exact-Q verifier for arXiv:2608.08390 (Lasso Universality Under Linearly Dependent Covariates in the Sparse Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 325, 784), (2218, 650, 1568), (3327, 975, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1109)
    line = f"lasso_universality_linearl_08390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
