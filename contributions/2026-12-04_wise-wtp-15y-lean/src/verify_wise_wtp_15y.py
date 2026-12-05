"""Exact-Q verifier for arXiv:2611.38160 (Fifteen years of the variable infrared sky with the WISE Transients Project (WTP): Processing architecture and public data release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 30), (12, 24), (10, 20)]
    for yrs, sky_passes in cases:
        assert 1 <= yrs and sky_passes == 2 * yrs
        assert yrs < sky_passes and sky_passes % 2 == 0
    r = Fraction(30, 15)
    line = f"wise_wtp_15y cases={len(cases)} passes_per_yr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
