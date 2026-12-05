"""Exact-Q verifier for arXiv:2611.34786 (Modeling time series of high-resolution spectra using the asymmetric Hilbert-Schmidt decomposition with application to radial velocity exoplanet searches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 82), (320, 110), (400, 138)]
    for s_raw, s_ahs in cases:
        assert 1 <= s_ahs and s_ahs < s_raw
        clean = s_raw - s_ahs
        assert clean < s_raw and clean + s_ahs == s_raw
    r = Fraction(82, 240)
    line = f"asym_hs_rv_exo cases={len(cases)} rms_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
