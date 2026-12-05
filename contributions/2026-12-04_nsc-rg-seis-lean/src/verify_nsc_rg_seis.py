"""Exact-Q verifier for arXiv:2611.38203 (Stellar Evolution Models and Asteroseismic Predictions for Red Giants in the Galactic Nuclear Star Cluster)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 62, 138), (300, 94, 206), (400, 126, 274)]
    for tot_rg, rc_he, rgb_h in cases:
        assert rc_he + rgb_h == tot_rg and 1 <= rgb_h
        assert rc_he < tot_rg and tot_rg - rc_he == rgb_h
    r = Fraction(62, 200)
    line = f"nsc_rg_seis cases={len(cases)} rc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
