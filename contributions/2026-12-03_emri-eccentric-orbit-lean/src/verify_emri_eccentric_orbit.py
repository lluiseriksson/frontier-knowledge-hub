"""Exact-Q audit for arXiv:2612.02809 (Abhishek Hegade K. R., Alexander J. Dittmann, Callum W. Fairbairn):
Eccentric Extreme-Mass-Ratio-Inspirals in Gaseous Disks:
exact rational verification of eccentric Keplerian orbital geometry (0 < e < 1, semi-major axis a > 0):
pericenter r_p = a*(1 - e) and apocenter r_a = a*(1 + e) satisfy:
1. 0 < r_p < a < r_a < 2*a;
2. Exact semi-major sum r_p + r_a == 2*a and exact semi-minor product r_p * r_a == a^2 * (1 - e^2) == b^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    a = Fraction(10)
    for e in (Fraction(1, 10), Fraction(1, 2), Fraction(4, 5)):
        rp, ra = a * (1 - e), a * (1 + e)
        assert 0 < rp < a < ra < 2 * a
        assert rp + ra == 2 * a
        assert rp * ra == a * a * (1 - e * e)
    checks.append("emri_eccentric_orbit:kepler_rp_ra_identities=3/3")
    payload = "|".join(checks)
    print("EMRI_ECCENTRIC_ORBIT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
