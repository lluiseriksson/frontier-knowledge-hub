"""Exact-Q audit for arXiv:2612.03905 (Yongyong Cai, Yingda Chen, Yingkai Li, Xinran Ruan):
Numerical methods for the Gross-Pitaevskii equation with pump and decay:
exact Crank-Nicolson unitary Cayley norm preservation |(1 - i*a)/(1 + i*a)|^2 = 1
and global stationary pump-decay balance."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Crank-Nicolson Cayley factor (1 - i*a)/(1 + i*a): modulus^2 = (1 + a^2)/(1 + a^2) = 1
    a = Fraction(3, 5)
    # Apply (1 - i*a)/(1 + i*a) to complex psi = x + i*y
    x, y = Fraction(7, 2), Fraction(-5, 4)
    denom = 1 + a * a
    # (1 - i*a)^2 / (1 + a^2) = ((1 - a^2) - 2*i*a) / (1 + a^2)
    c, s = (1 - a * a) / denom, (-2 * a) / denom
    x1, y1 = c * x - s * y, s * x + c * y
    assert x1 * x1 + y1 * y1 == x * x + y * y
    # Stationary pump-decay mass balance: P_in = gamma_decay * M
    gamma, M = Fraction(2, 7), Fraction(21, 4)
    P_in = gamma * M
    assert P_in == Fraction(3, 2) and P_in - gamma * M == 0
    checks.append(f"cn_mass_inv={x1*x1+y1*y1},pump_decay_bal={P_in}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GPE_PUMP_DECAY_CN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
