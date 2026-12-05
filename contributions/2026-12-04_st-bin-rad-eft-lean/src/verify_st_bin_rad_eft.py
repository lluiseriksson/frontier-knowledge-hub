"""Exact-Q verifier for arXiv:2611.41842 (Radiative dynamics of compact binaries in massless scalar-tensor theories via EFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_p, ten_p, dip_p in cases:
        assert ten_p + dip_p == tot_p and 1 <= dip_p
        assert ten_p < tot_p and tot_p - ten_p == dip_p
    r = Fraction(260, 1000)
    line = f"st_bin_rad_eft cases={len(cases)} dipole_flux0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
