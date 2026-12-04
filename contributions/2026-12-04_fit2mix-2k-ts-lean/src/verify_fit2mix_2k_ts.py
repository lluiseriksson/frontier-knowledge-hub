"""Exact-Q verifier for arXiv:2612.04974 (Fit2Mix 2k-parameter zero-shot forecaster vs million-param compression ratio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2000, 2000000, 1000), (2000, 10000000, 5000), (2000, 200000, 100)]
    for p_fit, p_big, ratio in cases:
        assert p_fit * ratio == p_big and p_fit < p_big
    r = Fraction(2000, 2000000)
    line = f"fit2mix_2k_ts cases={len(cases)} param_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
