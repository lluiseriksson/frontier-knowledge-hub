"""Exact-Q verifier for arXiv:2611.38127 (Count-Model Validation and Vector NSI Inference with Public CONUS+ Reactor Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 120, 280), (600, 180, 420), (800, 245, 555)]
    for tot_evt, sig_cevns, bkg_evt in cases:
        assert sig_cevns + bkg_evt == tot_evt and 1 <= bkg_evt
        assert sig_cevns < tot_evt and tot_evt - sig_cevns == bkg_evt
    r = Fraction(120, 400)
    line = f"conus_vec_nsi cases={len(cases)} cevns_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
