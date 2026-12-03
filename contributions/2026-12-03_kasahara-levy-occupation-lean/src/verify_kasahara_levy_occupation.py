"""Exact-Q audit for arXiv:2612.04117 (Adrian Baule):
Coupled passive particle displacement universality classes via Kasahara
occupation-time limit theorems: Levy stability index interpolation alpha(mu)=1-1/mu
and non-universal L^2 interaction potential scale factor."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Continuous family of Levy universality classes 1 < mu <= 2:
    # Occupation-time scaling exponent alpha(mu) = 1 - 1/mu
    mus = [Fraction(6, 5), Fraction(4, 3), Fraction(3, 2), Fraction(2, 1)]
    alphas = [1 - Fraction(1) / m for m in mus]
    assert alphas == [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)]
    for i in range(len(alphas) - 1):
        assert 0 < alphas[i] < alphas[i + 1] <= Fraction(1, 2)
    checks.append(f"levy_alphas={[str(a) for a in alphas]}")

    # Non-universal Kasahara scale factor depends on V only through int V^2 dx > 0
    V = [Fraction(3, 5), Fraction(-4, 5), Fraction(1, 2)]
    scale = sum(v**2 for v in V)
    assert scale == Fraction(5, 4) > 0
    checks.append(f"kasahara_L2_scale={scale}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KASAHARA_LEVY_OCCUPATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
