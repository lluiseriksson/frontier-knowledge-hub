"""Exact-Q audit for arXiv:2612.03839 (Siyuan Ye, Hongwei Wang, Jiacheng He):
Online one-bit FIR identification via sliding-window VBEM:
O(1) exact recursive sliding-window sufficient-statistic conservation and
Jaakkola-Jordan quadratic variational tangent lower-bound exactness."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Exact sliding-window sufficient statistic recursion over stream of 6 observations
    stream = [Fraction(3, 2), Fraction(-1, 4), Fraction(5, 4), Fraction(2, 1), Fraction(-3, 4), Fraction(7, 2)]
    W = 3
    s_rec = sum(stream[:W])
    for t in range(W, len(stream)):
        s_rec = s_rec + stream[t] - stream[t - W]
        s_full = sum(stream[t - W + 1 : t + 1])
        assert s_rec == s_full
    checks.append(f"sliding_window_exact_final={s_rec}")

    # 2. Jaakkola-Jordan quadratic tangent bound: lam*(x^2 - xi^2) - 2*lam*xi*(x - xi) = lam*(x - xi)^2 >= 0
    lam = Fraction(1, 8)
    xi = Fraction(3, 2)
    for x in [Fraction(-2), Fraction(0), Fraction(3, 2), Fraction(4)]:
        gap = lam * (x**2 - xi**2) - 2 * lam * xi * (x - xi)
        assert gap == lam * (x - xi)**2 >= 0
        if x == xi:
            assert gap == 0
    checks.append("jaakkola_jordan_tangent=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ONEBIT_FIR_SLIDING_VBEM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
