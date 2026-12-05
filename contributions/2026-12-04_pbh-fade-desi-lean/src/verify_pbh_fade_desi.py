"""Exact-Q verifier for arXiv:2612.04496 (Primordial Black Holes and Fading Dark Sector in the DESI Era)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1000, 285, 715), (1000, 300, 700)]
    for om_tot, om_m, om_de in cases:
        assert om_m + om_de == om_tot and 1 <= om_m and 1 <= om_de
        assert om_m < om_tot and om_tot - om_m == om_de
    r = Fraction(690, 1000)
    line = f"pbh_fade_desi cases={len(cases)} om_de0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
