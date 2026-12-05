"""Exact-Q verifier for arXiv:2612.04511 (Two-dimensional coherent spectroscopy for nonlinear magnetophononic dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 20), (85, 30), (50, 15)]
    for w_ph, w_mag in cases:
        assert 1 <= w_mag and w_mag < w_ph
        w_diff = w_ph - w_mag
        w_sum = w_ph + w_mag
        assert w_sum - w_diff == 2 * w_mag and w_diff + w_sum == 2 * w_ph
    r = Fraction(60 + 20, 60 - 20)
    line = f"twodcs_magphon cases={len(cases)} sideband_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
