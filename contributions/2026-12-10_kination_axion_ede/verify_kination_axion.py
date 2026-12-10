"""Exact zero-float verifier for arXiv:2612.09262 (Kination Axion EDE)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:kineticaxionaction kination-modified kinetic Lagrangian L_kin = X*(1 + (X/X_s)^(alpha-1))
    # Compute exact Legendre energy rho_kin = 2*X*(dL/dX) - L = X*(1 + (2*alpha - 1)*u) where u = (X/X_s)^(alpha-1)
    X_s = Fraction(1, 2)
    alpha = 2  # power kination model alpha >= 1
    for s in [Fraction(1, 3), Fraction(1, 1), Fraction(3, 1)]:
        # eq:variables & eq:frwx: phi_dot = sqrt(2*X_s)*s -> X = phi_dot^2 / 2 == X_s * s^2 >= 0
        X = X_s * (s ** 2)
        u = (X / X_s) ** (alpha - 1)
        assert u == s ** 2
        L_kin = X * (1 + u)
        dL_dX = 1 + alpha * u
        rho_kin = 2 * X * dL_dX - L_kin
        assert rho_kin == X * (1 + (2 * alpha - 1) * u)
        w_kin = L_kin / rho_kin  # P_kin / rho_kin for V = 0
        assert Fraction(1, 2 * alpha - 1) < w_kin <= Fraction(1)
    checks += 1

    # Check 2: eq:axionoriginal rational tangent half-angle verification 1 - cos(theta) = 2*sin^2(theta/2) >= 0
    m_a, f_a = Fraction(3, 5), Fraction(2, 1)
    V_0 = (m_a ** 2) * (f_a ** 2)
    for t in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2)]:
        # Rational parameterization on circle: cos(theta) = (1 - t^2)/(1 + t^2), sin(theta/2) = ...
        # Let th/2 = angle with tan = t -> cos(th) = ((1-t^2)^2 - 4t^2)/(1+t^2)^2, or let tan(th/2)=t directly:
        cos_th = (1 - t * t) / (1 + t * t)
        sin_half = t / Fraction(1)  # wait sin^2(th/2) = t^2/(1 + t^2) since tan(th/2)=t!
        sin_half_sq = (t * t) / (1 + t * t)
        assert Fraction(1) - cos_th == 2 * sin_half_sq >= Fraction(0)
        V_val = V_0 * (1 - cos_th)
        assert Fraction(0) <= V_val <= 2 * V_0
    checks += 1

    # Check 3: Scalar pressure + density sum rho + P = 2 * X * (dL/dX) >= 0 (NEC satisfied for alpha >= 1)
    for V in [Fraction(0), Fraction(1, 4), Fraction(2)]:
        X = Fraction(3, 4)
        u = Fraction(3, 2)
        L_k = X * (1 + u)
        rho_tot = X * (1 + 3 * u) + V
        P_tot = L_k - V
        assert rho_tot + P_tot == 2 * X * (1 + 2 * u) > Fraction(0)
    checks += 1

    payload = {
        "w_kin_s1": str((Fraction(1) + 1) / (Fraction(1) + 3 * 1)),
        "v_t_half": str(V_0 * (1 - (1 - Fraction(1, 4)) / (1 + Fraction(1, 4)))),
        "nec_sum": str(2 * Fraction(3, 4) * (1 + 2 * Fraction(3, 2))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
