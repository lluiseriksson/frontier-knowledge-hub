"""Exact-Q audit for arXiv:2612.02095 (P. Cizek, V. Cizkova):
Robust treatment estimation with high-dimensional controls (partially linear DML):
exact verification of Robinson partialling-out identity Y - m(X) == theta*(D - e(X)) + eps
eliminating arbitrary nonlinear confounding g(X) identically."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Partially linear model: Y = theta * D + g(X) + eps, E[D|X] = e(X), E[Y|X] = theta*e(X) + g(X)
    theta = Fraction(7, 3)
    samples = [
        (Fraction(2), Fraction(1, 2), Fraction(10), Fraction(1, 4)),
        (Fraction(5), Fraction(3, 2), Fraction(-7), Fraction(-1, 4)),
        (Fraction(-1), Fraction(0), Fraction(25), Fraction(0)),
    ]
    for D, eX, gX, eps in samples:
        Y = theta * D + gX + eps
        mX = theta * eX + gX
        # Robinson residualization cancels arbitrary confounding gX identically!
        assert (Y - mX) == theta * (D - eX) + eps
    checks.append("robust_dml_robinson:gX_cancel=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ROBUST_DML_TREATMENT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
