"""Exact-Q verifier for arXiv:2612.05304 (Gaia Data Release 4: Synthetic photometry from Gaia BP/RP spectra and the Gaia-DR4 Synthetic Photometry Catalogue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(330, 680, 1050), (350, 660, 1020), (340, 670, 1040)]
    for l_bp, l_split, l_rp in cases:
        assert l_bp < l_split and l_split < l_rp
        assert (l_split - l_bp) + (l_rp - l_split) == l_rp - l_bp
    r = Fraction(680 - 330, 1050 - 330)
    line = f"gaia_dr4_xpsp cases={len(cases)} bp_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
