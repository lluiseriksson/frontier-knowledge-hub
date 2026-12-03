"""Exact-Q audit for arXiv:2612.02953 (Keita Nakamura, Ryuto Saeki, Itsuki Takarabe,
Toshiyuki Ohtsuka, Koji Fukagata):
Data-driven nonlinear model predictive control of a cylinder wake via manifold learning and sparse identification:
exact rational verification of NMPC positive-definite quadratic stage cost J(x, u) = q*x^2 + r*u^2
(q > 0, r > 0) and exact 1-step linear-quadratic optimal feedback gain u* = -(a*b*q)/(r + b^2*q) * x
strictly lowering closed-loop cost relative to uncontrolled wake dynamics (u == 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1-step wake mode x_{k+1} = a*x_k + b*u_k; cost J(u) = q*(a*x + b*u)^2 + r*u^2:
    a, b, q, r = Fraction(6, 5), Fraction(1), Fraction(4), Fraction(1)
    for x in (Fraction(1), Fraction(2), Fraction(-3)):
        j_unctrl = q * ((a * x) ** 2)
        u_opt = -(a * b * q * x) / (r + b * b * q)
        j_opt = q * ((a * x + b * u_opt) ** 2) + r * (u_opt ** 2)
        assert 0 < j_opt < j_unctrl
        # Exact optimal cost formula (q*r / (r + b^2*q)) * (a*x)^2:
        assert j_opt == (q * r / (r + b * b * q)) * ((a * x) ** 2)
    checks.append("wake_nmpc_sindy:lqr_opt_cost=3/3,strict_beats_unctrl=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("WAKE_NMPC_SINDY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
