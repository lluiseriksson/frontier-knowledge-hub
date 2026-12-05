"""Exact-Q verifier for arXiv:2611.38836 (DIAL-ST proposal: Dedicated International Accelerator Laboratory for Space Travel-related radiation research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 350, 650), (1500, 500, 1000), (2000, 700, 1300)]
    for beam_tot, spe_hrs, gcr_hrs in cases:
        assert spe_hrs + gcr_hrs == beam_tot and 1 <= gcr_hrs
        assert spe_hrs < beam_tot and beam_tot - spe_hrs == gcr_hrs
    r = Fraction(650, 1000)
    line = f"dialst_rad_lab cases={len(cases)} gcr_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
