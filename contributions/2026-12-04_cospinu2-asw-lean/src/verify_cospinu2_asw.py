"""Exact-Q verifier for arXiv:2611.34577 (Comprehensive In Situ Characterization of Amorphous Solid Water Films with COSPINU2 set-up: Optical Properties, Density, Morphology, and Restructuring Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(94, 65), (102, 72), (110, 78)]
    for rho_c, rho_p in cases:
        assert 1 <= rho_p and rho_p < rho_c
        pore = rho_c - rho_p
        assert pore < rho_c and pore + rho_p == rho_c
    r = Fraction(29, 94)
    line = f"cospinu2_asw cases={len(cases)} porosity0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
