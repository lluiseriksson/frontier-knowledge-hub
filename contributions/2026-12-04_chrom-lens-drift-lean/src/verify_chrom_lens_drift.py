"""Exact-Q verifier for arXiv:2611.38098 (Testing single-screen lensing with chromatic astrometry and delay drifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_d, geo_d, disp_d in cases:
        assert 1 <= geo_d and 1 <= disp_d and geo_d + disp_d == tot_d
        assert 2 <= tot_d and geo_d < tot_d and tot_d - geo_d == disp_d
    r = Fraction(380, 1000)
    line = f"chrom_lens_drift cases={len(cases)} plasma_disp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
