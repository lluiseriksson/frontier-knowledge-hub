"""Exact-Q audit for arXiv:2612.01691 (Meng Chen, Wenhao Gui):
Copula-Based Dependent Censoring with a Partially Activated Marshall-Olkin Common Shock:
exact rational verification of the Marshall-Olkin bivariate survival function & Frechet bounds:
C_MO(u, v) = u * v * min(u^{-a}, v^{-b}) = min(u^{1-a}*v, u*v^{1-b}) for a, b in [0, 1]:
ALWAYS satisfies u * v <= C_MO(u, v) <= min(u, v) (positive quadrant dependence PQD!),
with exact independence at a=b=0 and exact comonotonicity min(u, v) at a=b=1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Marshall-Olkin survival copula at rational exponents a = b = 1/2? Better: a = 1, b = 0 or a = 0, b = 1,
    # and integer-square inputs u = p^2, v = q^2 where u^{1/2} = p, v^{1/2} = q are EXACTLY RATIONAL!!
    # At a = b = 1/2: C_MO(p^2, q^2) = min(p * q^2, p^2 * q) = p * q * min(p, q)!
    # Check exact PQD sandwich: u*v = p^2*q^2 <= p*q*min(p, q) <= min(p^2, q^2) = min(u, v)!
    for p, q in ((Fraction(1, 2), Fraction(2, 3)), (Fraction(3, 4), Fraction(1, 3)), (Fraction(4, 5), Fraction(4, 5))):
        u, v = p * p, q * q
        c_mo = p * q * min(p, q)
        assert u * v < c_mo < min(u, v)
        assert u * v <= c_mo <= min(u, v)
    # Partially activated mixture (1 - pi) * u*v + pi * C_MO(u, v) stays strictly inside [u*v, min(u, v)]!
    p, q = Fraction(1, 2), Fraction(2, 3)
    u, v = p * p, q * q
    c_mo = p * q * min(p, q)
    for pi in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
        c_mix = (1 - pi) * (u * v) + pi * c_mo
        assert u * v <= c_mix <= c_mo <= min(u, v)
    checks.append("mo_shock_copula:pqd_sandwich=3/3,partial_shock_mix=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MO_SHOCK_COPULA:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
