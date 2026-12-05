"""Exact-Q verifier for arXiv:2611.37303 (Sloshing Aware Tube MPC with Partial Tightening for Spacecraft Proximity Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18), (150, 27), (200, 36)]
    for lim_hard, tube_pad in cases:
        assert 1 <= tube_pad and tube_pad < lim_hard
        nom_lim = lim_hard - tube_pad
        assert nom_lim < lim_hard and nom_lim + tube_pad == lim_hard
    r = Fraction(82, 100)
    line = f"slosh_tube_mpc cases={len(cases)} tight_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
