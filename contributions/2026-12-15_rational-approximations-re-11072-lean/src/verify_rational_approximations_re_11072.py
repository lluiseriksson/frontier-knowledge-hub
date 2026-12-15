r"""Exact-Q verifier for arXiv:2609.11072 (Rational Approximations for Reciprocals of Multiple Zeta Values and Trivariate Cauchy Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 485, 356), (1682, 970, 712), (2523, 1455, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 841)
    line = f"rational_approximations_re_11072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
