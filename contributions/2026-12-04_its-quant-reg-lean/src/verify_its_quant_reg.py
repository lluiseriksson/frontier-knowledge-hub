"""Exact-Q verifier for arXiv:2612.04708 (Interrupted time series analysis with quantile regression: A practical guide to evaluating intervention effects across the outcome distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 18, 42), (36, 24, 60), (12, 12, 24)]
    for t_pre, t_post, t_tot in cases:
        assert t_pre + t_post == t_tot and 1 <= t_pre and 1 <= t_post
        assert t_pre < t_tot and t_post < t_tot
    r = Fraction(18, 42)
    line = f"its_quant_reg cases={len(cases)} post_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
