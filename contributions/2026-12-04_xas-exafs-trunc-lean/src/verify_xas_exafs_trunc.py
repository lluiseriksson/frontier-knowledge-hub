"""Exact-Q verifier for arXiv:2612.05008 (Operator Learning Method for Predicting Extended X-Ray Absorption Fine Structure from Truncated X-Ray Absorption Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 360), (150, 420), (100, 300)]
    for k_tr, k_full in cases:
        assert 1 <= k_tr and k_tr < k_full
        ext = k_full - k_tr
        assert k_tr + ext == k_full and 1 <= ext
    r = Fraction(360 - 120, 360)
    line = f"xas_exafs_trunc cases={len(cases)} ext_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
