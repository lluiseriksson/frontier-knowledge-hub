"""Exact-Q audit for arXiv:2612.02752 (J. Wehrung-Montpezat, A.-M. Lagrange, A. Boccaletti, S. N. Raymond, P. Rubini, F. Kiefer):
A JWST-Gaia Search for Cold Giants in Hot Rocks and Rocky Worlds:
exact rational verification of Gaia astrometric excess-noise RUWE > 1.4 companion flag (RUWE^2 = chi2 / dof):
RUWE^2 > (14/10)^2 = 49/25 holds IF AND ONLY IF 25 * chi2 > 49 * dof!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    cut2 = Fraction(14, 10) ** 2  # 49/25
    for chi2, dof, flagged in ((100, 50, True), (50, 25, True), (49, 25, False), (30, 25, False)):
        assert (Fraction(chi2, dof) > cut2) == flagged == (25 * chi2 > 49 * dof)
    checks.append("jwst_gaia_ruwe:1p4_threshold_iff=4/4")
    payload = "|".join(checks)
    print("JWST_GAIA_RUWE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
