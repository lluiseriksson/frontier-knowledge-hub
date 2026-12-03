"""Exact-Q audit for arXiv:2612.03688 (L. Clews, J. H. Croston, Y. Gong, M. J. Hardcastle, H. Dickinson, B. Mingo):
A MeerKAT spectropolarimetric investigation of the tailed FRI radio galaxy NGC 1044:
exact rational verification of Faraday rotation-measure scaling dchi = RM * (lam1^2 - lam2^2):
between MeerKAT L-band (1.28 GHz -> longer lam1) and S-band (2.62 GHz -> shorter lam2 < lam1),
any positive RM > 0 produces strictly positive polarization-angle rotation dchi > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c = Fraction(300)  # Mm/s
    lam1 = c / Fraction(1280)  # m (L-band)
    lam2 = c / Fraction(2620)  # m (S-band)
    assert 0 < lam2 < lam1
    for RM in (Fraction(10), Fraction(50)):
        dchi = RM * (lam1 * lam1 - lam2 * lam2)
        assert dchi > 0
    checks.append("meerkat_faraday_rm:ls_band_rotation=2/2")
    payload = "|".join(checks)
    print("MEERKAT_FARADAY_RM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
