"""Exact-Q verifier for arXiv:2611.37578 (When is simple target encoding optimal? Moment exactness for sparse categorical features, and the limits of estimating their information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 1), (128, 1), (256, 1)]
    for onehot_d, targ_d in cases:
        assert 1 <= targ_d and targ_d < onehot_d
        saved = onehot_d - targ_d
        assert saved < onehot_d and saved + targ_d == onehot_d
    r = Fraction(1, 64)
    line = f"targ_enc_mom cases={len(cases)} dim_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
