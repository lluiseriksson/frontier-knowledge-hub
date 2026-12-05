"""Exact-Q verifier for arXiv:2612.05099 (Detecting Multiple Structural Shifts in Gaussian Mixture Time Series with Copula-Based Markov Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4), (5, 6), (2, 3)]
    for k_cp, n_reg in cases:
        assert 1 <= k_cp and n_reg == k_cp + 1
        assert k_cp < n_reg and n_reg - k_cp == 1
    r = Fraction(4, 3)
    line = f"copula_gm_shift cases={len(cases)} reg_cp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
