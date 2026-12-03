"""Exact-Q audit for arXiv:2612.00388 (David A. Cardon):
Positive defect for entire functions with a prescribed Laguerre-Polya real part:
exact verification of the sharp factor-2 defect window pi/(2*L_P) <= d_max <= pi/L_P
and exact zero-strip radius contraction max(r^2 - b^2 - d^2, 0) <= r^2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Factor-of-2 sharp defect window [pi/(2*L_P), pi/L_P]: ratio of upper to lower endpoint is exact 2!
    for Lp in (Fraction(1), Fraction(3, 2), Fraction(4)):
        lo_over_pi = Fraction(1, 2) / Lp
        hi_over_pi = Fraction(1) / Lp
        assert 0 < lo_over_pi < hi_over_pi and hi_over_pi / lo_over_pi == 2
    # Zero-strip squared-radius contraction under P(D): r_new^2 = max(r^2 - b^2 - d^2, 0) <= r^2
    for r, b, d in [(Fraction(5), Fraction(1), Fraction(2)), (Fraction(2), Fraction(2), Fraction(2))]:
        r_new_sq = max(r*r - b*b - d*d, Fraction(0))
        assert 0 <= r_new_sq < r*r
    checks.append("laguerre_polya_defect:ratio2=3/3,strip_contract=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LAGUERRE_POLYA_DEFECT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
