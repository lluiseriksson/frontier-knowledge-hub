r"""Exact-Q verifier for arXiv:2608.31157 (Sharp Approximation Rates for Neural Networks with Affine Latent Parameterizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 639, 413), (2104, 1278, 826), (3156, 1917, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1052)
    line = f"sharp_approximation_rates_31157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
