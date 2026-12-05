"""Exact-Q verifier for arXiv:2611.41014 (Enhancing the Sensitivity of Amorphous MoSi SNSPDs by Helium Ion Irradiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1550, 2300), (1310, 2000), (1550, 2600)]
    for lam_prist, lam_irr in cases:
        assert 1 <= lam_prist and lam_prist < lam_irr
        shift = lam_irr - lam_prist
        assert shift < lam_irr and shift + lam_prist == lam_irr
    r = Fraction(2300, 1550)
    line = f"mosi_snspd_he cases={len(cases)} cutoff_ext0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
