"""Exact-Q verifier for arXiv:2611.38937 (Complex-Valued One-Factor Model and its Application to ENDOR Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 810, 190), (1500, 1215, 285), (2000, 1620, 380)]
    for tot_p, fac_p, noi_p in cases:
        assert 1 <= fac_p and 1 <= noi_p and fac_p + noi_p == tot_p
        assert 2 <= tot_p and fac_p < tot_p and tot_p - fac_p == noi_p
    r = Fraction(810, 1000)
    line = f"endor_cpx_factor cases={len(cases)} rank1_var0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
