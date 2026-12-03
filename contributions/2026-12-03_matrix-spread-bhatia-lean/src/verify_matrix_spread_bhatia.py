"""Exact-Q audit for arXiv:2612.01024 (Mamta Verma, Ravinder Kumar):
Matrix Spread Bounds via Positive Linear Maps and Applications:
exact rational verification of the Bhatia-Davis inequality & Popoviciu matrix-spread lower bound:
for eigenvalues lambda_1 <= ... <= lambda_n in [m, M] with mean mu and variance sigma^2,
sigma^2 <= (M - mu)*(mu - m) <= (M - m)^2 / 4 => spread (M - m) >= 2 * sigma!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    spectra = [
        [Fraction(1), Fraction(3), Fraction(5)],
        [Fraction(0), Fraction(2), Fraction(2), Fraction(6)],
        [Fraction(-3), Fraction(1), Fraction(4), Fraction(6)],
    ]
    for eigs in spectra:
        n = len(eigs)
        m, M = min(eigs), max(eigs)
        mu = sum(eigs) / n
        var = sum((x - mu) * (x - mu) for x in eigs) / n
        # Bhatia-Davis: var <= (M - mu) * (mu - m)
        bd = (M - mu) * (mu - m)
        # Popoviciu: (M - mu) * (mu - m) <= (M - m)^2 / 4
        pop = (M - m) * (M - m) / 4
        assert var <= bd <= pop
        assert 4 * var <= (M - m) * (M - m)
    checks.append("matrix_spread_bhatia:bd_le_pop=3/3,spread_lb=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MATRIX_SPREAD_BHATIA:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
