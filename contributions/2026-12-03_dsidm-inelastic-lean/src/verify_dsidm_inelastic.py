"""Exact-Q audit for arXiv:2612.02780 (Yash Koushal, Arka Banerjee, Susmita Adhikari):
Cosmological N-Body Simulations of Dissipative Self-Interacting Dark Matter:
exact rational verification of 2-body dissipative (inelastic) dark-matter collision mechanics:
for equal-mass particles with COM velocity v_cm and relative half-velocity u -> r*u (restitution
factor 0 <= r < 1):
1. Total linear momentum is IDENTICALLY conserved: (v_cm + r*u) + (v_cm - r*u) == 2*v_cm;
2. Total kinetic energy strictly drops by exact dissipation dE == (1 - r^2) * u^2 > 0 (for u != 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    vcm, u = Fraction(3), Fraction(4)
    p0 = (vcm + u) + (vcm - u)
    e0 = ((vcm + u) ** 2 + (vcm - u) ** 2) / 2
    for r in (Fraction(0), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        v1p, v2p = vcm + r * u, vcm - r * u
        assert v1p + v2p == p0
        ep = (v1p * v1p + v2p * v2p) / 2
        assert e0 - ep == (1 - r * r) * (u * u) > 0
    checks.append("dsidm_inelastic:mom_cons=4/4,energy_dissip_exact=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DSIDM_INELASTIC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
