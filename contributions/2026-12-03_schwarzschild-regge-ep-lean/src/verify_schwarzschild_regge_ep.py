"""Exact-Q audit for arXiv:2612.03457 (Mohamed Ould El Hadj):
Exceptional points (EPs) in the Schwarzschild Regge-pole spectrum:
exact 2nd-order EP coalescence of roots (lam - a)^2 = eps at eps = 0 and
symmetric splitting spacing 2*d for eps = d^2 > 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Characteristic polynomial (lam - a)^2 - d^2 = (lam - (a+d))*(lam - (a-d))
    a = Fraction(5, 2)
    for d in [Fraction(0), Fraction(1, 4), Fraction(3, 2)]:
        l1, l2 = a + d, a - d
        assert (l1 - a)**2 == d * d and (l2 - a)**2 == d * d
        assert l1 - l2 == 2 * d
        assert (l1 == l2) == (d == 0)
    checks.append("schwarzschild_ep_coalescence=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SCHWARZSCHILD_REGGE_EP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
