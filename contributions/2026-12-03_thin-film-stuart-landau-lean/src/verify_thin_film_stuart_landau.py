"""Exact-Q audit for arXiv:2612.02122 (Toby Kay, Serafim Kalliadasis):
Rupture times of fluctuating thin liquid films via stochastic Stuart-Landau equation:
exact supercritical amplitude drift f(A) = A*(mu - g*A^2) sign trichotomy
(growth for 0 < A^2 < mu/g, equilibrium at g*A^2 = mu, saturation for g*A^2 > mu)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Supercritical Stuart-Landau: mu = 9/4, g = 1 -> equilibrium A_* = 3/2 (g*A_*^2 = 9/4 = mu)
    mu, g = Fraction(9, 4), Fraction(1)
    drift = lambda A: A * (mu - g * A * A)
    assert drift(Fraction(1)) > 0         # sub-equilibrium growth
    assert drift(Fraction(3, 2)) == 0     # exact nonlinear equilibrium
    assert drift(Fraction(2)) < 0         # super-equilibrium saturation
    checks.append(f"stuart_landau:d(1)={drift(Fraction(1))}>0,d(3/2)=0,d(2)={drift(Fraction(2))}<0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("THIN_FILM_STUART_LANDAU:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
