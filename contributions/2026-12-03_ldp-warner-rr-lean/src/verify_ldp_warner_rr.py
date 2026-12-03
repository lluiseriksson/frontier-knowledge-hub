"""Exact-Q audit for arXiv:2612.02541 (Xinyu Li, Xuebin Ren, Shusen Yang, Qing Han, Kaijia Lei et al.):
Data Poisoning Attacks and Defenses to Local Differential Privacy Protocols: A Survey:
exact rational verification of Warner's Randomized Response (RR) unbiased frequency estimation:
with truth-reporting probability p = e^eps / (e^eps + 1) > 1/2 (flip prob q = 1 - p < 1/2),
if true population frequency is f in [0, 1], expected reported frequency is y = p*f + q*(1 - f)
and exact debiased estimator f_hat = (y - q) / (p - q) == f IDENTICALLY for all f in [0, 1]!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Test multiple privacy-budget ratios E = e^eps in {2, 3, 5, 10}:
    for E in (Fraction(2), Fraction(3), Fraction(5), Fraction(10)):
        p = E / (E + 1)
        q = Fraction(1) / (E + 1)
        assert p + q == 1 and p > Fraction(1, 2) > q > 0
        for f in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(7, 10), Fraction(1)):
            y = p * f + q * (1 - f)
            f_hat = (y - q) / (p - q)
            assert f_hat == f
    checks.append("ldp_warner_rr:unbiased_inversion_20=20/20")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LDP_WARNER_RR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
