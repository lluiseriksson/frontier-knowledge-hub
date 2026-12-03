"""Exact-Q audit for arXiv:2612.03434 (Gaia Collaboration, L. M. Sarro, R. L. Smart, A. Mohandasan, A. C. Lanzafame):
Gaia Data Release 4: The bottom of the main sequence:
exact rational verification of the bottom-of-main-sequence absolute-magnitude selection cut M_G > 9.5:
with apparent magnitude m and distance modulus mu = m - M_G, a star passes the faint-end cut M_G > 19/2
IF AND ONLY IF 2 * (m - mu) > 19!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    cut = Fraction(19, 2)
    for m, mu, expected in ((Fraction(15), Fraction(5), True),
                            (Fraction(14), Fraction(5), False),
                            (Fraction(18), Fraction(6), True)):
        MG = m - mu
        assert (MG > cut) == expected == (2 * (m - mu) > 19)
    checks.append("gaia_ultracool_cut:mg_gt_9p5_iff=3/3")
    payload = "|".join(checks)
    print("GAIA_ULTRACOOL_CUT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
