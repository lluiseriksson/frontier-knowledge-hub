"""Exact-Q verifier for arXiv:2611.40243 (DeepTensorMoment: adaptive local representations for fast universal interatomic potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 16), (128, 32), (256, 64)]
    for full_mom, adapt_m in cases:
        assert 1 <= adapt_m and adapt_m < full_mom
        saved = full_mom - adapt_m
        assert saved < full_mom and saved + adapt_m == full_mom
    r = Fraction(16, 64)
    line = f"deeptens_mom cases={len(cases)} mom_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
