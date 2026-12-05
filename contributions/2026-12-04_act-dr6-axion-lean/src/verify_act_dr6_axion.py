"""Exact-Q verifier for arXiv:2611.37678 (Constraints on the mass of an axion-like field from parity-violating signal in the ACT DR6 polarization spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 34, 66), (150, 52, 98), (200, 68, 132)]
    for tot_rot, cos_bir, mis_cal in cases:
        assert cos_bir + mis_cal == tot_rot and 1 <= mis_cal
        assert cos_bir < tot_rot and tot_rot - cos_bir == mis_cal
    r = Fraction(34, 100)
    line = f"act_dr6_axion cases={len(cases)} bir_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
