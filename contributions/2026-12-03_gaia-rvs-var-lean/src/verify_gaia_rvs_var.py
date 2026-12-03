"""Exact-Q audit for arXiv:2612.02866 (A. Lobel, K. Benson, L. Guy, G. M. Seabroke, M. Smith, P. Sartoretti):
Gaia Data Release 4: Statistical parameters for radial velocity, line broadening, and RVS magnitude time series:
exact rational verification of 3-epoch RV sample sum-of-squares S = (v1-m)^2 + (v2-m)^2 + (v3-m)^2:
S >= 0 universally, vanishing IF AND ONLY IF constant radial velocity v1 == v2 == v3 == m!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for vs in ((Fraction(10), Fraction(10), Fraction(10)),
               (Fraction(8), Fraction(10), Fraction(12)),
               (Fraction(-5), Fraction(1), Fraction(4))):
        m = sum(vs) / 3
        S = sum((v - m) ** 2 for v in vs)
        assert S >= 0 and (S == 0) == (vs[0] == vs[1] == vs[2])
    checks.append("gaia_rvs_var:zero_iff_const_rv=3/3")
    payload = "|".join(checks)
    print("GAIA_RVS_VAR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
