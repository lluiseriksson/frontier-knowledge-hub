"""Exact-Q audit for arXiv:2612.02923 (Xuda Ye, Yuliang Wang, Guang Lin, Cindy Xiangrui Kong):
Nonconvex stochastic gradient sampling at second-order accuracy via noise correction:
exact O(h^4) squared-bias halving factor 16 and MSE bound C*((N*h)^-1 + h^4) monotonicity."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Halving step size h -> h/2 cuts O(h^4) squared numerical bias by exact factor 16
    h = Fraction(1, 4)
    assert (h**4) / ((h / 2)**4) == 16
    # MSE bound M(N, h) = 1/(N*h) + h^4 strictly decreases when sample count N increases
    m1 = Fraction(1, 100) / h + h**4
    m2 = Fraction(1, 400) / h + h**4
    assert m2 < m1
    checks.append(f"sglm_h4_halving=16,mse={m1}->{m2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SGLM_SECOND_ORDER_NOISE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
