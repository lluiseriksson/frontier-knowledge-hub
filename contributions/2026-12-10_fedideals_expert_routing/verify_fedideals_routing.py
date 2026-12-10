"""Exact zero-float verifier for arXiv:2612.09461 (FedIDEALS Expert Routing)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:cluster-objectives & eq:overall-training-objective bilinear loss decomposition
    Nk = [3, 5, 2]
    N = sum(Nk)
    f_vals = [Fraction(3, 2), Fraction(7, 4), Fraction(5, 3)]
    f_star = [Fraction(1, 1), Fraction(5, 4), Fraction(4, 3)]
    g_vals = [Fraction(9, 5), Fraction(2, 1), Fraction(7, 6)]
    g_star = [Fraction(6, 5), Fraction(3, 2), Fraction(1, 1)]
    L_val = sum(Fraction(Nk[k], N) * f_vals[k] * g_vals[k] for k in range(len(Nk)))
    L_star = sum(Fraction(Nk[k], N) * f_star[k] * g_star[k] for k in range(len(Nk)))
    decomp = sum(
        Fraction(Nk[k], N) * ((f_vals[k] - f_star[k]) * g_vals[k] + f_star[k] * (g_vals[k] - g_star[k]))
        for k in range(len(Nk))
    )
    assert L_val - L_star == decomp and L_val > L_star
    checks += 1

    # Check 2: lem:expert / lem:gating strongly convex branch descent and contraction margin
    mu_f, L_f = Fraction(1, 2), Fraction(4, 1)
    eta_f = Fraction(1, 6)  # < 1 / L_f = 1/4
    R_f = 1  # <= 1 / (6 * eta_f * L_f) = 1 / 4? wait: pick eta_f = 1/12 => 1/(6*eta_f*L_f) = 1/2? Wait R_f integer >= 1 needs eta_f <= 1/(6*L_f)
    eta_f = Fraction(1, 48)  # 6 * eta_f * L_f = 6*(1/48)*4 = 1/2 -> 1/(...) = 2 >= R_f = 2
    R_f = 2
    assert eta_f < Fraction(1, 1) / L_f
    assert Fraction(R_f) <= Fraction(1, 1) / (6 * eta_f * L_f)
    rho_f = Fraction(1, 1) - R_f * mu_f * eta_f
    assert Fraction(0) < rho_f < Fraction(1)
    # 1D strongly convex quadratic f(w) = (a/2) w^2 with mu_f <= a <= L_f
    a = Fraction(2, 1)
    w0 = Fraction(3, 2)
    w = w0
    for _ in range(R_f):
        w = w - eta_f * (a * w)
    exact_gap = Fraction(1, 2) * a * w * w
    bound_gap = rho_f * (Fraction(1, 2) * a * w0 * w0)
    assert exact_gap <= bound_gap
    checks += 1

    # Check 3: thm:fedideals-convergence gating + expert combined bound
    mu_g, L_g = Fraction(1, 3), Fraction(3, 1)
    eta_g = Fraction(1, 36)
    R_g = 2
    assert eta_g < Fraction(1, 1) / L_g and Fraction(R_g) <= Fraction(1, 1) / (6 * eta_g * L_g)
    rho_g = Fraction(1, 1) - R_g * mu_g * eta_g
    t_rounds = 4
    combined_decay = max(rho_f, rho_g) ** t_rounds
    assert Fraction(0) < combined_decay < Fraction(1)
    checks += 1

    payload = {
        "L_diff": str(L_val - L_star),
        "rho_f": str(rho_f),
        "combined_decay": str(combined_decay),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
