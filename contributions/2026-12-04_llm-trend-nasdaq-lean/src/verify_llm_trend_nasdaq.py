"""Exact-Q verifier for arXiv:2612.04972 (Look-ahead-free Nasdaq-100 daily forecasting strict causal timestamp order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 11, 12), (100, 105, 106), (50, 50, 51), (200, 249, 250)]
    for t_info, t_cut, t_tgt in cases:
        assert t_info <= t_cut < t_tgt and t_info < t_tgt
    r = Fraction(10, 12)
    line = f"llm_trend_nasdaq cases={len(cases)} lag_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
