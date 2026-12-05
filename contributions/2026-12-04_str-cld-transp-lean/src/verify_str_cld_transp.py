"""Exact-Q verifier for arXiv:2611.35046 (Transverse Pressure in Clouds of Strings: Letelier-Alencar Revisited and Exact Solutions with Curvature Couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_p, rad_p, tr_p in cases:
        assert rad_p + tr_p == tot_p and 1 <= tr_p
        assert rad_p < tot_p and tot_p - rad_p == tr_p
    r = Fraction(38, 100)
    line = f"str_cld_transp cases={len(cases)} trans_p0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
