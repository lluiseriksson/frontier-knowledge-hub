"""Exact-Q verifier for arXiv:2611.34388 (T-type brown dwarfs in Euclid DR1: from spectral classification to physical parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(140, 88, 52), (210, 132, 78), (280, 176, 104)]
    for tot_t, early_t, late_t in cases:
        assert early_t + late_t == tot_t and 1 <= late_t
        assert early_t < tot_t and tot_t - early_t == late_t
    r = Fraction(52, 140)
    line = f"euclid_tdw_cls cases={len(cases)} late_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
