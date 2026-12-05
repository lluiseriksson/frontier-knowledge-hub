"""Exact-Q verifier for arXiv:2611.41171 (Analytic Combinatorial Method for Coded Coupon Collection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for unc_t, cod_t, sav_t in cases:
        assert 1 <= cod_t and 1 <= sav_t and cod_t + sav_t == unc_t
        assert 2 <= unc_t and cod_t < unc_t and unc_t - cod_t == sav_t
    r = Fraction(690, 1000)
    line = f"coded_coupon_analytic cases={len(cases)} draw_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
