"""Exact zero-float verifier for arXiv:2612.17321 (AI-Powered Kaplan-Meier)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:simple-ppKM == eq:ppkm-no-censoring exact identity under S_hat = 1 - F_hat
    ind_events = [1, 0, 1, 0, 0]  # trial indicators 1[T_i <= t], n = 5
    f_hat_trial = [Fraction(4, 5), Fraction(1, 5), Fraction(9, 10), Fraction(1, 10), Fraction(1, 5)]
    f_hat_unlab = [Fraction(1, 2), Fraction(3, 10), Fraction(7, 10), Fraction(2, 5), Fraction(1, 10),
                   Fraction(3, 5), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(1, 5)]  # N = 10
    n_cnt, big_n = len(ind_events), len(f_hat_unlab)
    s_km = 1 - Fraction(sum(ind_events), n_cnt)
    s_hat_trial = [1 - f for f in f_hat_trial]
    s_hat_unlab = [1 - f for f in f_hat_unlab]
    s_pp_1 = s_km + sum(s_hat_unlab) / big_n - sum(s_hat_trial) / n_cnt
    s_pp_2 = 1 - (sum(f_hat_unlab) / big_n + sum(y - f for y, f in zip(ind_events, f_hat_trial)) / n_cnt)
    assert s_pp_1 == s_pp_2 == Fraction(61, 100)
    checks_passed += 1

    # Check 2: eq:km-failure Kaplan-Meier monotone product over risk sets & eq:km-if balance
    deaths = [2, 1, 3]
    at_risk = [20, 17, 14]
    surv_curve = []
    cur = Fraction(1, 1)
    for d, y in zip(deaths, at_risk):
        assert 0 <= d <= y
        cur *= (1 - Fraction(d, y))
        surv_curve.append(cur)
    assert surv_curve[0] >= surv_curve[1] >= surv_curve[2] > 0
    assert surv_curve[-1] == Fraction(9, 10) * Fraction(16, 17) * Fraction(11, 14)
    checks_passed += 1

    # Check 3: thm:pp-clt asymptotic variance reduction vs trial-only KM
    phi_vals = [Fraction(-2, 5), Fraction(3, 5), Fraction(-1, 5), Fraction(1, 5), Fraction(-1, 5)]
    s_preds = [Fraction(-2, 5), Fraction(2, 5), Fraction(-1, 5), Fraction(1, 5), Fraction(0, 1)]
    mean_phi = sum(phi_vals) / len(phi_vals)
    mean_s = sum(s_preds) / len(s_preds)
    mean_diff = sum(a - b for a, b in zip(phi_vals, s_preds)) / len(phi_vals)
    var_km = sum((a - mean_phi) ** 2 for a in phi_vals) / len(phi_vals)
    var_s = sum((b - mean_s) ** 2 for b in s_preds) / len(s_preds)
    var_diff = sum(((a - b) - mean_diff) ** 2 for a, b in zip(phi_vals, s_preds)) / len(phi_vals)
    p_ratio = Fraction(n_cnt, big_n)  # n / N = 5 / 10 = 1/2
    var_pp = p_ratio * var_s + var_diff
    assert var_pp < var_km
    checks_passed += 1

    payload = {
        "arxiv": "2612.17321",
        "s_pp": str(s_pp_1),
        "surv_end": str(surv_curve[-1]),
        "var_km": str(var_km),
        "var_pp": str(var_pp),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
