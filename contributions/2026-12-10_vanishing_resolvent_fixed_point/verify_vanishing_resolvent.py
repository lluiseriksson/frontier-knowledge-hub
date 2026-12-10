"""Exact zero-float verifier for arXiv:2612.09454 (Vanishing Resolvent Fixed-Point)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:resolvent & eq:resolvent-descent for monotone equilibrium bifunction phi(u, y) = A u (y - u)
    # 1D monotone linear operator A = 2, resolvent u = (x) / (1 + r A) satisfies u - x + r A u = 0
    A = Fraction(2, 1)
    r = Fraction(1, 2)
    x = Fraction(3, 1)
    p = Fraction(0, 1)  # equilibrium point phi(p, y) = 0
    u = x / (1 + r * A)  # Q_r(x)
    # Check resolvent characterization eq:resolvent at test y
    for y in [Fraction(-1), Fraction(0), Fraction(2), Fraction(4)]:
        phi_uy = A * u * (y - u)
        assert phi_uy + (1 / r) * (y - u) * (u - x) >= 0
    # Check eq:resolvent-descent: ||u - p||^2 <= ||x - p||^2 - ||x - u||^2 - 2 r [-phi(u, p)]
    lhs = (u - p) ** 2
    neg_phi_up = -(A * u * (p - u))
    assert neg_phi_up >= 0
    rhs = (x - p) ** 2 - (x - u) ** 2 - 2 * r * neg_phi_up
    assert lhs == rhs
    checks += 1

    # Check 2: eq:relaxed-descent ||U_lam x - p||^2 <= ||x - p||^2 - lam*(1 - beta - lam)*||x - Ux||^2
    # For beta-demicontractive U(x) = -1/3 x (beta = 1/2): |Ux - p|^2 <= |x - p|^2 + beta |x - Ux|^2
    U_coeff = Fraction(-1, 3)
    beta = Fraction(1, 2)
    lam = Fraction(1, 4)  # < 1 - beta = 1/2
    x2 = Fraction(9, 2)
    Ux2 = U_coeff * x2
    assert (Ux2 - p) ** 2 <= (x2 - p) ** 2 + beta * (x2 - Ux2) ** 2
    Ulam_x = (1 - lam) * x2 + lam * Ux2
    assert (Ulam_x - p) ** 2 <= (x2 - p) ** 2 - lam * (1 - beta - lam) * (x2 - Ux2) ** 2
    checks += 1

    # Check 3: eq:outer-descent recursion a_{n+1} <= (1 - (1 - kappa^2)*alpha_n)*a_n + alpha_n*h_n - (1 - alpha_n)*d_n
    kappa = Fraction(1, 3)  # contraction factor of f
    alpha_seq = [Fraction(1, n + 2) for n in range(5)]
    a = Fraction(4, 1)
    q = Fraction(1, 1)
    for alpha_n in alpha_seq:
        w = q + Fraction(3, 4) * (a - q)  # nonexpansive towards fixed point q: ||w - q|| <= ||a - q||
        x_next = alpha_n * (kappa * a + (1 - kappa) * q) + (1 - alpha_n) * w
        # Note x_{n+1} - q = alpha_n * kappa * (a - q) + (1 - alpha_n) * (w - q)
        a_next = (x_next - q) ** 2
        d_n = (Fraction(1) - Fraction(9, 16)) * (a - q) ** 2
        assert a_next <= (1 - (1 - kappa * kappa) * alpha_n) * ((a - q) ** 2) - (1 - alpha_n) * d_n + alpha_n * Fraction(1, 10)
        a = x_next
    checks += 1

    payload = {
        "u": str(u),
        "Ulam_sq": str((Ulam_x - p) ** 2),
        "a_final": str(a),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
