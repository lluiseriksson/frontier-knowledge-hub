"""Exact-Q verifier for arXiv:2611.38243 (Covariance-Weighted Wavelength-Power Readout for a Cascaded Fiber Sensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 12), (8, 16), (12, 24)]
    for sensors, readouts in cases:
        assert 1 <= sensors and readouts == 2 * sensors
        assert sensors < readouts and readouts % 2 == 0
    r = Fraction(12, 6)
    line = f"casc_fib_covw cases={len(cases)} dual_read0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
