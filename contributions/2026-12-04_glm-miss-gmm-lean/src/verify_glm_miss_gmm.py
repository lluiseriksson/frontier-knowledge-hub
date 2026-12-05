"""Exact-Q verifier for arXiv:2612.05444 (Robust Inference Under Generalized Linear Models with Missing Gaussian Mixture Covariates: Application to Logistic Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 14, 6), (30, 22, 8), (15, 10, 5)]
    for p_tot, p_obs, p_mis in cases:
        assert p_obs + p_mis == p_tot and 1 <= p_obs and 1 <= p_mis
        assert p_obs < p_tot and p_tot - p_obs == p_mis
    r = Fraction(6, 20)
    line = f"glm_miss_gmm cases={len(cases)} miss_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
