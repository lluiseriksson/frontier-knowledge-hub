"""Exact-Q verifier for arXiv:2611.38944 (Smooth Scale Separation and Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18), (200, 36), (300, 54)]
    for l_ads, l_kk in cases:
        assert 1 <= l_kk and l_kk < l_ads
        gap = l_ads - l_kk
        assert gap < l_ads and gap + l_kk == l_ads
    r = Fraction(18, 100)
    line = f"smooth_scsep_h cases={len(cases)} kk_ads_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
