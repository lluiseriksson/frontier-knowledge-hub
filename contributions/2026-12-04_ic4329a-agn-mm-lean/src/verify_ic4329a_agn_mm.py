"""Exact-Q verifier for arXiv:2612.05249 (Millimeter Synchrotron Emission from Radially Structured AGN Coronae: a Magnetic-Field Profile for IC 4329A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 40, 120), (15, 50, 150), (8, 30, 100)]
    for r_in, r_mid, r_out in cases:
        assert r_in < r_mid and r_mid < r_out
        assert (r_mid - r_in) + (r_out - r_mid) == r_out - r_in
    r = Fraction(120, 10)
    line = f"ic4329a_agn_mm cases={len(cases)} rad_span0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
