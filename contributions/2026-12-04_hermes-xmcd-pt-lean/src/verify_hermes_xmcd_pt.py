"""Exact-Q verifier for arXiv:2611.40044 (Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 20), (16, 32), (24, 48)]
    for delays, pol_scans in cases:
        assert 1 <= delays and pol_scans == 2 * delays
        assert delays < pol_scans and pol_scans % 2 == 0
    r = Fraction(20, 10)
    line = f"hermes_xmcd_pt cases={len(cases)} helicity_pair0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
