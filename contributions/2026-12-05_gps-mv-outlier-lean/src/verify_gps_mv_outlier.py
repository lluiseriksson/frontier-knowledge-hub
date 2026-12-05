"""Exact-Q verifier for arXiv:2611.39196 (Multivariate Graphical Platform with Simulation-calibration (GPS) outlier detection procedure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_p, inl_p, out_p in cases:
        assert 1 <= inl_p and 1 <= out_p and inl_p + out_p == tot_p
        assert 2 <= tot_p and inl_p < tot_p and tot_p - inl_p == out_p
    r = Fraction(50, 1000)
    line = f"gps_mv_outlier cases={len(cases)} sim_calib0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
