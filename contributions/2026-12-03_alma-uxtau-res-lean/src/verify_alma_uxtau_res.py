"""Exact-Q audit for arXiv:2612.02320 (Marie M. Rodriguez S., Laura M. Perez, Myriam Benisty, Sean M. Andrews, Jaehan Bae, John M. Carpenter):
A Compact Continuum Source Inside the UX Tau A Cavity:
exact rational verification of ALMA interferometric physical resolution R_au = theta_arcsec * d_pc:
at 70 mas (7/100 arcsec) and UX Tau A distance d = 142 pc, R_au = 9.94 au (~10 au), and sharper angular
beam (th2 < th1) strictly improves physical resolution!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    d = Fraction(142)  # pc
    th1, th2 = Fraction(140, 1000), Fraction(70, 1000)
    assert 0 < th2 * d < th1 * d
    assert th2 * d == Fraction(994, 100)
    checks.append("alma_uxtau_res:70mas_10au_scaling=1/1")
    payload = "|".join(checks)
    print("ALMA_UXTAU_RES:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
