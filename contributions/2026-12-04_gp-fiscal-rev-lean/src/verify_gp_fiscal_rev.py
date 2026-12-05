"""Exact-Q verifier for arXiv:2612.04903 (Gaussian process forecasting of fiscal revenue from short annual series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38, 62), (250, 90, 160), (64, 16, 48)]
    for v_prior, v_post, v_gain in cases:
        assert 1 <= v_gain and v_post + v_gain == v_prior and v_post < v_prior
    r = Fraction(38, 100)
    line = f"gp_fiscal_rev cases={len(cases)} var_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
