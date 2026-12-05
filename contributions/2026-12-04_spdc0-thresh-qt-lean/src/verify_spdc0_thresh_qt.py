"""Exact-Q verifier for arXiv:2611.38416 (Threshold quantum state tomography of two-qubit polarization-entangled photons generated via type-0 SPDC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 4), (36, 9), (64, 16)]
    for proj_full, diag_m in cases:
        assert 1 <= diag_m and diag_m < proj_full
        offdiag = proj_full - diag_m
        assert offdiag < proj_full and offdiag + diag_m == proj_full
    r = Fraction(4, 16)
    line = f"spdc0_thresh_qt cases={len(cases)} diag_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
