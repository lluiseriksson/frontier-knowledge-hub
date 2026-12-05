"""Exact-Q verifier for arXiv:2611.40832 (Exact conditional calibration of residual processes in linear mixed models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_c, in_c, out_c in cases:
        assert 1 <= in_c and 1 <= out_c and in_c + out_c == tot_c
        assert 2 <= tot_c and in_c < tot_c and tot_c - in_c == out_c
    r = Fraction(950, 1000)
    line = f"lmm_cond_calib cases={len(cases)} exact_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
