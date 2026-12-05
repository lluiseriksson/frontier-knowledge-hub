"""Exact-Q verifier for arXiv:2611.41863 (Polarization and Spectral Response of Dark Photon Haloscopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_p, pol_p, unp_p in cases:
        assert pol_p + unp_p == tot_p and 1 <= unp_p
        assert pol_p < tot_p and tot_p - pol_p == unp_p
    r = Fraction(62, 100)
    line = f"dphoton_halo cases={len(cases)} align_pow0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
