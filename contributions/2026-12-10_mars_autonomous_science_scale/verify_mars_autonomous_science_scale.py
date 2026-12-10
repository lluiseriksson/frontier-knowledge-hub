"""Exact zero-float verifier for arXiv:2612.15488 (Science of Autonomous Research & Discovery I / MARS)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: MARS normalized compute efficiency CE_n and time factor TF_n exact scaling laws (eq:mars-normalized)
    # CE_n = (1 + r) / (n * (1 + r * n^{-1/k})), TF_n = (1 + r * n^{-1/k}) / (1 + r)
    # Using k = 2 and square n = 4 (n^{-1/k} = 1/2), verify exact rational identity n * CE_n * TF_n == 1 & local exponents sum == 1!
    r_seq = Fraction(3, 2)
    n_agents = 4
    inv_n_pow = Fraction(1, 2)  # 4^(-1/2)
    ce_n = (Fraction(1) + r_seq) / (n_agents * (Fraction(1) + r_seq * inv_n_pow))
    tf_n = (Fraction(1) + r_seq * inv_n_pow) / (Fraction(1) + r_seq)
    assert ce_n == Fraction(5, 14) and tf_n == Fraction(7, 10)
    assert n_agents * ce_n * tf_n == Fraction(1)
    assert ce_n < Fraction(1)  # single tuned agent is more compute-efficient than multiagent!
    # Local scaling exponents: beta = u / (k*(1+u)), alpha = 1 - beta -> alpha + beta == 1
    u_val = Fraction(3, 4)
    k_val = 2
    beta_loc = u_val / (k_val * (Fraction(1) + u_val))
    alpha_loc = Fraction(1) - beta_loc
    assert beta_loc == Fraction(3, 14) and alpha_loc == Fraction(11, 14)
    assert alpha_loc + beta_loc == Fraction(1)
    checks_passed += 1

    # Check 2: Bernoulli capped-horizon / independent multiagent compute efficiency CE_n = (1 - (1-p)^n)/(np) <= 1
    p_step = Fraction(1, 4)
    for n in (1, 2, 3, 4):
        p_any = Fraction(1) - (Fraction(1) - p_step) ** n
        ce_bern = p_any / (n * p_step)
        assert Fraction(0) < ce_bern <= Fraction(1)
        if n > 1:
            assert ce_bern < Fraction(1)
    checks_passed += 1

    # Check 3: NK landscape correlation rho(d) and Coupon-Collector inclusion-exclusion CDF & expectation (eq:rough-app-nk-rho, eq:mars-coupon)
    n_nk, k_nk = 8, 2
    rho_vals = [Fraction(math.comb(n_nk - k_nk - 1, d), math.comb(n_nk, d)) for d in range(4)]
    assert rho_vals == [Fraction(1), Fraction(5, 8), Fraction(5, 14), Fraction(5, 28)]
    assert all(rho_vals[i] > rho_vals[i + 1] for i in range(len(rho_vals) - 1))
    # Coupon collector with h = 3 families out of N = 6 categories at t = 4 steps + E[tau_1] = N * H_h
    n_cat, h_fam, t_step = 6, 3, 4
    f_prop = sum(((-1) ** j) * math.comb(h_fam, j) * ((Fraction(1) - Fraction(j, n_cat)) ** t_step) for j in range(h_fam + 1))
    exp_tau = n_cat * sum(Fraction(1, j) for j in range(1, h_fam + 1))
    # F_prop(4) = 1 - 3*(5/6)^4 + 3*(4/6)^4 - (3/6)^4 = (1296 - 1875 + 768 - 81)/1296 = 108/1296 = 1/12!
    assert f_prop == Fraction(1, 12)
    assert exp_tau == Fraction(11)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15488",
        "ce_n": str(ce_n),
        "tf_n": str(tf_n),
        "f_prop": str(f_prop),
        "exp_tau": str(exp_tau),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
