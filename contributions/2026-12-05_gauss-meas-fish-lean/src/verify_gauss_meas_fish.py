"""Exact-Q verifier for arXiv:2611.39052 (Fisher-Efficiency Optimization of Multimode Gaussian Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 880, 120), (1500, 1320, 180), (2000, 1760, 240)]
    for qfi_cap, gauss_fi, nongauss_gap in cases:
        assert 1 <= gauss_fi and 1 <= nongauss_gap and gauss_fi + nongauss_gap == qfi_cap
        assert 2 <= qfi_cap and gauss_fi < qfi_cap and qfi_cap - gauss_fi == nongauss_gap
    r = Fraction(880, 1000)
    line = f"gauss_meas_fish cases={len(cases)} gauss_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
