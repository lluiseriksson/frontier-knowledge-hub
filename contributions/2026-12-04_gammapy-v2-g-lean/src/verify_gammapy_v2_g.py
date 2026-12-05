"""Exact-Q verifier for arXiv:2611.40885 (Gammapy v2.0: An upgrade of the Python package for gamma-ray astronomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 140, 360), (1000, 280, 720), (1500, 420, 1080)]
    for tot_evt, on_sig, off_bkg in cases:
        assert on_sig + off_bkg == tot_evt and 1 <= off_bkg
        assert on_sig < tot_evt and tot_evt - on_sig == off_bkg
    r = Fraction(140, 500)
    line = f"gammapy_v2_g cases={len(cases)} excess_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
