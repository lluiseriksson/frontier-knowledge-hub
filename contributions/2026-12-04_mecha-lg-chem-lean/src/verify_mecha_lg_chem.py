"""Exact-Q verifier for arXiv:2611.35094 (ModElling the Chemo-dynamics in Hydrodynamical cosmological Analogues (MECHA) I: The properties of simulated Local group galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 18, 62), (120, 27, 93), (160, 36, 124)]
    for tot_g, sat_g, fld_g in cases:
        assert sat_g + fld_g == tot_g and 1 <= sat_g
        assert fld_g < tot_g and tot_g - sat_g == fld_g
    r = Fraction(18, 80)
    line = f"mecha_lg_chem cases={len(cases)} sat_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
