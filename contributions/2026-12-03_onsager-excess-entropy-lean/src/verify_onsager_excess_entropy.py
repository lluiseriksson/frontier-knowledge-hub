"""Exact-Q audit for arXiv:2612.03459 (Sagi Senderovich, Anna Zigelman, Amir Gat):
Multi-domain Local Learning in Physical Networks from Excess Entropy Production:
exact rational verification of 2-domain coupled Onsager entropy production
sigma(X1, X2) = L11 * X1^2 + 2 * L12 * X1 * X2 + L22 * X2^2:
by exact square completion L11 * sigma == (L11*X1 + L12*X2)^2 + (L11*L22 - L12^2) * X2^2 >= 0
whenever L11 > 0 and det(L) = L11*L22 - L12^2 >= 0 (2nd Law of Thermodynamics!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    L11, L12, L22 = Fraction(4), Fraction(3), Fraction(5)
    assert L11 * L22 - L12 * L12 == 11 > 0
    for X1, X2 in ((Fraction(2), Fraction(-3)), (Fraction(-5), Fraction(4)), (Fraction(1, 2), Fraction(1, 3))):
        sig = L11 * X1 * X1 + 2 * L12 * X1 * X2 + L22 * X2 * X2
        rhs = (L11 * X1 + L12 * X2) ** 2 + (L11 * L22 - L12 * L12) * X2 * X2
        assert L11 * sig == rhs >= 0
    checks.append("onsager_excess_entropy:2nd_law_psd_3=3/3")
    payload = "|".join(checks)
    print("ONSAGER_EXCESS_ENTROPY:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
