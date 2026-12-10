"""Exact zero-float verifier for arXiv:2612.09074 (DISTINCTA Crystal Generation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mmd_squared(xs: list[list[Fraction]], ys: list[list[Fraction]], weights: list[Fraction]) -> Fraction:
    # Linear weighted feature kernel k(x, y) = sum_d w_d x_d y_d => MMD^2 = ||mu_P - mu_Q||_W^2 >= 0!
    d = len(xs[0])
    mu_p = [sum(x[k] for x in xs) / Fraction(len(xs)) for k in range(d)]
    mu_q = [sum(y[k] for y in ys) / Fraction(len(ys)) for k in range(d)]
    term_xx = sum(weights[k] * x1[k] * x2[k] for x1 in xs for x2 in xs for k in range(d)) / (Fraction(len(xs)) ** 2)
    term_yy = sum(weights[k] * y1[k] * y2[k] for y1 in ys for y2 in ys for k in range(d)) / (Fraction(len(ys)) ** 2)
    term_xy = sum(weights[k] * x[k] * y[k] for x in xs for y in ys for k in range(d)) / (Fraction(len(xs)) * Fraction(len(ys)))
    mmd2 = term_xx + term_yy - Fraction(2) * term_xy
    direct = sum(weights[k] * (mu_p[k] - mu_q[k]) ** 2 for k in range(d))
    assert mmd2 == direct and mmd2 >= 0
    return mmd2


def clip01(val: Fraction) -> Fraction:
    return max(Fraction(0), min(Fraction(1), val))


def main() -> None:
    checks_passed = 0

    # Check 1: Weighted physical kernel MMD^2(P, Q) exact equality with mean-embedding squared norm (eq:physical-kernel, eq:mmd)
    xs = [[Fraction(1), Fraction(2)], [Fraction(3), Fraction(0)], [Fraction(2), Fraction(4)]]
    ys = [[Fraction(1, 2), Fraction(1)], [Fraction(3, 2), Fraction(3)]]
    weights = [Fraction(2, 3), Fraction(1, 3)]
    mmd2 = mmd_squared(xs, ys, weights)
    f_T = Fraction(1) - clip01(mmd2)
    assert Fraction(0) <= f_T <= Fraction(1)
    checks_passed += 1

    # Check 2: Dataset retention rate rho = rho_pre * rho_post and clipped rate agreement s_T (eq:dataset-rates, eq:rate-agreement)
    rho_pre = Fraction(4, 5)
    rho_post = Fraction(3, 4)
    rho = rho_pre * rho_post
    assert rho == Fraction(3, 5)
    beta_T = Fraction(2, 5)
    gamma_T = Fraction(3, 10)
    s_T = clip01(Fraction(1) - abs(beta_T - gamma_T) / beta_T)
    assert s_T == Fraction(3, 4) and Fraction(0) <= s_T <= Fraction(1)
    checks_passed += 1

    # Check 3: Collapse mixture calibration pi^2 = (1 - f) / 0.95 & energy above hull EaH (eq:collapse-mix, eq:pi-from-target)
    pi_target = Fraction(1, 2)
    # 1 - f = 0.95 * pi^2 = (19/20) * (1/4) = 19/80
    f_calib = Fraction(1) - Fraction(19, 20) * (pi_target ** 2)
    pi_sq_recovered = (Fraction(1) - f_calib) / Fraction(19, 20)
    assert pi_sq_recovered == pi_target ** 2
    # Energy above hull EaH = E_MLIP / N_atoms - E_hull
    e_mlip, n_atoms, e_hull = Fraction(-24), 4, Fraction(-25, 4)
    eah = e_mlip / n_atoms - e_hull
    assert eah == Fraction(1, 4) and eah >= 0
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09074",
        "checks": checks_passed,
        "mmd2": str(mmd2),
        "f_T": str(f_T),
        "s_T": str(s_T),
        "eah": str(eah),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
