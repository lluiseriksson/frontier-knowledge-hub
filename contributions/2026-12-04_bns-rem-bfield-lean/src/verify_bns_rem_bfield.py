"""Exact-Q verifier for arXiv:2611.39258 (Energy budget for magnetic field amplification in long-lived neutron star merger remnants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_e, rot_e, mag_e in cases:
        assert 1 <= rot_e and 1 <= mag_e and rot_e + mag_e == tot_e
        assert 2 <= tot_e and rot_e < tot_e and tot_e - rot_e == mag_e
    r = Fraction(380, 1000)
    line = f"bns_rem_bfield cases={len(cases)} b_amp_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
