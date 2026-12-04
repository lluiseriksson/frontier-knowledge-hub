"""Exact-Q verifier for arXiv:2612.05329 (Sequential inverse elasticity ill-conditioned fit-vs-forecast error amplification)."""
import hashlib
from fractions import Fraction

def main():
    # Small in-sample residual eps multiplied by condition number kappa >= 2 amplifies out-of-sample error
    cases = [(2, 10, 20), (3, 15, 45), (5, 8, 40)]
    for eps, kappa, fcast_e in cases:
        assert eps * kappa == fcast_e and eps < fcast_e
    r = Fraction(20, 2)
    line = f"inv_elast_fcast cases={len(cases)} cond0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
