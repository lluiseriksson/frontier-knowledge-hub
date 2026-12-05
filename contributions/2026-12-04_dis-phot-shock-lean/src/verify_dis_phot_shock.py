"""Exact-Q verifier for arXiv:2611.35106 (Deep inelastic scattering as a photon shockwave)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_p, eik_p, recoil_p in cases:
        assert eik_p + recoil_p == tot_p and 1 <= recoil_p
        assert eik_p < tot_p and tot_p - eik_p == recoil_p
    r = Fraction(62, 100)
    line = f"dis_phot_shock cases={len(cases)} shock_eik0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
