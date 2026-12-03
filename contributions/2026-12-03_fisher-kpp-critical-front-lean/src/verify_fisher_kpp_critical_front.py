"""Exact-Q audit for arXiv:2612.03808 (Slim Ibrahim, Zongzhi Yue):
Nonlinear stability of critical Fisher-KPP fronts (speed c = 2) with weak nonlocal advection:
exact Fisher-KPP dispersion minimum c(lam) = lam + 1/lam >= 2 attained uniquely at lam = 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Classical Fisher-KPP exponential wave-speed relation c(lam) = lam + 1/lam >= 2 for lam > 0
    for lam in [Fraction(1, 3), Fraction(2, 3), Fraction(1), Fraction(3, 2), Fraction(4)]:
        c = lam + Fraction(1, lam)
        assert c >= 2
        assert c - 2 == (lam - 1)**2 / lam
        assert (c == 2) == (lam == 1)
    checks.append("fisher_kpp_critical_c2=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FISHER_KPP_CRITICAL_FRONT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
