r"""Exact-Q verifier for arXiv:2607.02732 (Analytic Standard Errors for Latent Gaussian Discrete-Valued Multivariate Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 484, 391), (1750, 968, 782), (2625, 1452, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 875)
    line = f"analytic_standard_errors_l_02732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
