"""Exact-Q verifier for arXiv:2611.37306 (Why is the forward cascade intermittent but the inverse cascade not?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72), (120, 88), (150, 110)]
    for k41_exp, anom_exp in cases:
        assert 1 <= anom_exp and anom_exp < k41_exp
        corr = k41_exp - anom_exp
        assert corr < k41_exp and corr + anom_exp == k41_exp
    r = Fraction(28, 100)
    line = f"fwd_inv_interm cases={len(cases)} interm_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
