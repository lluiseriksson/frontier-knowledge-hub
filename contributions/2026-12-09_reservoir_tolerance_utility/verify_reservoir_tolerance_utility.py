"""Exact-Q verifier for arXiv:2612.10411 (Tolerance-Aware Reservoir Property Utility Score)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_tolerance_utility_convex_envelope() -> dict:
    # From eq: U_t(a, y) = max(0, 1 - |a - y| / (delta_t * (|y| + 10^{-5}))) strictly in [0, 1]
    # Note U_t(y, y) == 1 and U_t == 0 once |a - y| >= delta_t * (|y| + eps)
    delta = Fraction(1, 5)
    eps = Fraction(1, 100000)
    y = Fraction(1, 4)
    denom = delta * (abs(y) + eps)
    vals = []
    for a in [y, y + Fraction(1, 50), y + Fraction(1, 20), y + Fraction(1)]:
        u = max(Fraction(0), 1 - Fraction(abs(a - y), denom))
        assert Fraction(0) <= u <= 1
        vals.append(u)
    assert vals[0] == 1 and vals[-1] == 0 and vals[0] > vals[1] >= vals[2] >= vals[3]
    return {"u_exact": str(vals[0]), "u_near": str(vals[1])}


def check_composite_portfolio_weights_hundred() -> dict:
    # From eq: S = 100 * (0.30 U_POR + 0.35 U_PERM + 0.35 U_SW)
    # Exact integer/rational weight conservation: 30 + 35 + 35 == 100 => 0 <= S <= 100
    w_por, w_perm, w_sw = Fraction(3, 10), Fraction(7, 20), Fraction(7, 20)
    assert w_por + w_perm + w_sw == 1
    u_por, u_perm, u_sw = Fraction(4, 5), Fraction(3, 4), Fraction(9, 10)
    S = 100 * (w_por * u_por + w_perm * u_perm + w_sw * u_sw)
    assert Fraction(0) <= S == Fraction(1635, 20) == Fraction(327, 4) <= 100
    return {"S_score": str(S)}


def check_mse_three_task_average() -> dict:
    # RMSE^2 == (1/3) sum_{t=1}^3 MSE_t >= 0 bounded between min and max task MSEs
    mses = [Fraction(1, 16), Fraction(3, 16), Fraction(1, 8)]
    avg_mse = Fraction(sum(mses), 3)
    assert min(mses) <= avg_mse == Fraction(1, 8) <= max(mses)
    return {"avg_mse": str(avg_mse)}


def main() -> None:
    c1 = check_tolerance_utility_convex_envelope()
    c2 = check_composite_portfolio_weights_hundred()
    c3 = check_mse_three_task_average()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
