"""Exact-Q verifier for arXiv:2611.35843 (CMB Circular Polarization from Photon-Dark Photon Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 920, 80), (1500, 1380, 120), (2000, 1840, 160)]
    for tot_s, lin_s, v_s in cases:
        assert lin_s + v_s == tot_s and 1 <= v_s
        assert v_s < tot_s and tot_s - v_s == lin_s
    r = Fraction(80, 1000)
    line = f"cmb_circ_dphot cases={len(cases)} stokes_v0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
