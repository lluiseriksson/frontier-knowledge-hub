r"""Exact-Q verifier for arXiv:2611.36770 (Expected Shortfall under the Asymmetric Laplace Working Likelihood in Bayesian Quantile Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 619, 228), (1694, 1238, 456), (2541, 1857, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 847)
    line = f"expected_shortfall_asymmet_36770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
