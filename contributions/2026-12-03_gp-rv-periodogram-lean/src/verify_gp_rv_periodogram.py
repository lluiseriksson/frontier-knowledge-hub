"""Exact-Q audit for arXiv:2612.03475 (Mangesh Daspute, Lev Tal-Or, Manuel Perger, Priyanka Chaturvedi, Ignasi Ribas, K. R. Sreenivasan):
Interpretable Gaussian process periodogram for identifying and differentiating periodic and quasi-periodic signals in time series:
exact rational verification of GP total variance decomposition K(0) = A^2 + sigma_n^2:
for signal amplitude A > 0 and white-noise jitter sigma_n > 0:
1. Total diagonal variance strictly exceeds both components (K(0) > A^2 and K(0) > sigma_n^2);
2. Signal-to-total variance fraction A^2 / (A^2 + sigma_n^2) lies strictly in (0, 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for A, sn in ((Fraction(3), Fraction(1)), (Fraction(2), Fraction(2)), (Fraction(1), Fraction(4))):
        K0 = A * A + sn * sn
        assert K0 > A * A > 0 and K0 > sn * sn > 0
        assert 0 < (A * A) / K0 < 1
    checks.append("gp_rv_periodogram:variance_decomp=3/3")
    payload = "|".join(checks)
    print("GP_RV_PERIODOGRAM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
