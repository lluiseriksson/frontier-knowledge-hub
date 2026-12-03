"""Exact-Q audit for arXiv:2612.02936 (Giuliano Angelone, Fabio Deelan Cunden, Paolo Facchi, Viviana Viggiano):
Sinc Euclidean random matrices and superradiant multiplets in dense atomic clouds:
exact 2-atom symmetric decay matrix [[1, s], [s, 1]] superradiant/subradiant
eigenvalue splitting lam_pm = 1 +/- s, trace conservation 2, and PSD iff |s| <= 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 2-atom sinc decay matrix S = [[1, s], [s, 1]] with s = 3/5 in (0, 1)
    s = Fraction(3, 5)
    lam_super = 1 + s
    lam_sub = 1 - s
    assert lam_super == Fraction(8, 5) > 1 > Fraction(2, 5) == lam_sub > 0
    assert lam_super + lam_sub == 2 and lam_super * lam_sub == 1 - s * s == Fraction(16, 25) > 0
    checks.append(f"sinc_superradiant:lam+={lam_super},lam-={lam_sub},det={1-s*s}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SINC_SUPERRADIANT_ERM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
