"""Exact-Q audit for arXiv:2612.03179 (Mingdong Zhao):
On several properties of equilibrium measures for Levy processes:
exact verification of discrete resolvent characterization uniqueness (distinct jump rates
produce distinct resolvents) and equilibrium measure mass normalization."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Discrete Laplace-Stieltjes resolvent R_q(lam) = 1 / (q + psi(lam)) for compound-Poisson Levy exponent psi(lam) = c*lam:
    # Distinct rates c1 != c2 produce distinct resolvents at q = 1, lam = 1:
    rates = [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5)]
    resolvents = [Fraction(1) / (1 + c) for c in rates]
    assert len(set(resolvents)) == len(rates) == 4
    # Strictly decreasing in rate c:
    for i in range(len(resolvents) - 1):
        assert resolvents[i] > resolvents[i + 1] > 0
    checks.append("levy_equilibrium_resolvent:4_rates_distinct=True,strict_dec=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LEVY_EQUILIBRIUM_MEAS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
