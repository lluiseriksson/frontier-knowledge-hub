"""Exact-Q audit for arXiv:2612.03259 (Shun Zhou, Fangwei Han, Qi Zhang, Shen V. Chong):
Octupolar magneto-optics of altermagnets: Spin conservation, spin-orbit coupling, and surfaces:
exact rational verification of the spin-splitter conductivity polarization bound:
for nonnegative spin-channel conductivities sigma_up, sigma_dn >= 0, total charge conductivity
sigma_tot = sigma_up + sigma_dn and spin-splitter conductivity Delta_sigma = sigma_up - sigma_dn
satisfy exact polarization bound -sigma_tot <= Delta_sigma <= sigma_tot, vanishing iff sigma_up == sigma_dn!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for su, sd in ((Fraction(5), Fraction(1)), (Fraction(3), Fraction(3)),
                   (Fraction(0), Fraction(4)), (Fraction(7, 2), Fraction(1, 2))):
        stot = su + sd
        dsig = su - sd
        assert -stot <= dsig <= stot
        assert (dsig == 0) == (su == sd)
    checks.append("altermag_spinsplit:pol_bounds=4/4,zero_iff=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ALTERMAG_SPINSPLIT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
