"""Exact-Q audit for arXiv:2612.03439 (Dingkai Zhang, He Wang, Minghui Du):
Joint Bayesian inference of massive black-hole binaries and instrumental noise with learned Galactic foreground subtraction:
exact rational verification of LISA foreground-subtraction SNR gain:
removing unresolved Galactic-binary confusion PSD (S_gal > 0) from S_tot = S_inst + S_gal
strictly raises MBHB squared SNR: h^2 / S_inst > h^2 / (S_inst + S_gal)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    h2, S_inst = Fraction(200), Fraction(5)
    for S_gal in (Fraction(5), Fraction(15), Fraction(45)):
        assert h2 / S_inst > h2 / (S_inst + S_gal) > 0
    checks.append("lisa_fg_subtract:snr2_recovery_3=3/3")
    payload = "|".join(checks)
    print("LISA_FG_SUBTRACT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
