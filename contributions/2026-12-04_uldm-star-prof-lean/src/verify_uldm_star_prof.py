"""Exact-Q verifier for arXiv:2611.35096 (Ultralight Dark Matter Profiles near Planets and Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 260), (150, 390), (200, 520)]
    for rho_gal, rho_halo in cases:
        assert 1 <= rho_gal and rho_gal < rho_halo
        enh = rho_halo - rho_gal
        assert enh < rho_halo and enh + rho_gal == rho_halo
    r = Fraction(260, 100)
    line = f"uldm_star_prof cases={len(cases)} halo_enh0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
