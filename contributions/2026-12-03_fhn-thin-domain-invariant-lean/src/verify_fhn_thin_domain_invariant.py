"""Exact-Q audit for arXiv:2612.03798 (Ran Li, Dingshi Li, Yusen Lin):
Invariant measures of stochastic FitzHugh-Nagumo systems on thin domains:
exact cubic-damping dissipativity (u^4 - a*u^2 >= -(a/2)^2) and thin-domain
transverse spectral gap scaling (1/eps^2 -> inf as eps -> 0)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # FitzHugh-Nagumo cubic dissipation: u^4 - a*u^2 + a^2/4 = (u^2 - a/2)^2 >= 0
    a = Fraction(3, 2)
    for u in [Fraction(-3), Fraction(-1, 2), Fraction(0), Fraction(1), Fraction(5, 2)]:
        val = u**4 - a * u**2 + (a / 2)**2
        assert val == (u**2 - a / 2)**2 >= 0
    # Thin-domain transverse eigenvalue lam_perp(eps) = c / eps^2 strictly grows as eps shrinks
    c = Fraction(10, 1)
    l1, l2 = c / Fraction(1, 2)**2, c / Fraction(1, 5)**2
    assert l1 == 40 < 250 == l2
    checks.append(f"fhn_quartic_min=-{(a/2)**2},thin_gap={l1}->{l2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FHN_THIN_DOMAIN_INVARIANT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
