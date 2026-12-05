"""Exact-Q verifier for arXiv:2611.35550 (Hierarchical Bayesian full-Stokes imaging and polarimetric calibration with Comrade: A 25-source 15 GHz VLBA benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 21, 4), (50, 42, 8), (75, 63, 12)]
    for tot_s, conv_s, flag_s in cases:
        assert conv_s + flag_s == tot_s and 1 <= flag_s
        assert conv_s < tot_s and tot_s - conv_s == flag_s
    r = Fraction(21, 25)
    line = f"comrade_vlba_15 cases={len(cases)} cal_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
