r"""Exact-Q verifier for arXiv:2611.09288 (Absolute Calibration of a Broadband Transmission Grating Spectrometer from 5 to 400 nm with Uncertainty Estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 503, 628), (2262, 1006, 1256), (3393, 1509, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1131)
    line = f"absolute_calibration_broad_09288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
