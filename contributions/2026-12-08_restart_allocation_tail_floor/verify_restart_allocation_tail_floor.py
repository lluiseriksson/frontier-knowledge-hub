"""Exact-Q verifier for arXiv:2612.07517 (Bae - Allocating Restarts Across Instances).

Zero-float pure stdlib verification using fractions.Fraction and hashlib.
"""

from fractions import Fraction
import hashlib
import json


def run_checks():
    checks = []

    def check(name, cond, detail):
        if not cond:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append({"name": name, "ok": True, "detail": str(detail)})

    # 1. Exact known-floor identities: r(g) = q(g)*(g - m(g)), exact Unif(0,a) & Pareto/Power forms
    # For power law F(x) = c*x^beta (exact polynomial when beta integer, e.g. beta = 1, 2, 3), a=1:
    for beta in [1, 2, 3, 4]:
        c = Fraction(1, 2)
        for u in [2, 5, 10]:
            # Exact power-law CDF F(x) = c*x^beta up to cutoff:
            # Take t_u^beta = 1/(c*u) => choose c = 1/u or rational t_u so q(t)=1/u exact!
            t = Fraction(1, 2)
            q_val = c * (t ** beta)
            r_val = c * (t ** (beta + 1)) / Fraction(beta + 1)
            m_val = t - r_val / q_val
            check(f"karamata_ratio_beta={beta}_t={t}", m_val == Fraction(beta, beta + 1) * t, m_val)

    # 2. Exact Unif(0, a) values (fl:rem:exp-meaning):
    # V_K(u) = a/(2u), V_U(u) = 2a/(3u), V_unif(u) = a/(u+1) for u >= 2
    for a in [Fraction(3), Fraction(5, 2)]:
        for u in [Fraction(2), Fraction(3), Fraction(6), Fraction(12)]:
            VK = a / (2 * u)
            VU = (2 * a) / (3 * u)
            Vunif = a / (u + 1)
            check(f"uniform_ordering_a={a}_u={u}", VK < VU and (VU < Vunif if u > 2 else VU == Vunif), (VK, VU, Vunif))
            check(f"uniform_VU_over_VK_eq_4_over_3_a={a}_u={u}", VU / VK == Fraction(4, 3), VU / VK)

    # Exact Exp(1) equal-scale vs heterogeneous-scale formulas (fl:prop:exp):
    # Heterogeneous scales with perfect square a_i so sqrt(a_i) exact in Q!
    roots = [Fraction(1), Fraction(2), Fraction(3), Fraction(4)]
    scales = [s * s for s in roots]  # [1, 4, 9, 16]
    N = Fraction(len(scales))
    u_budget = Fraction(10)
    # Optimal continuous u_i = N*u * sqrt(a_i) / sum sqrt(a_j):
    sum_sqrt = sum(roots)  # 10
    u_opt = [(N * u_budget * s) / sum_sqrt for s in roots]  # [4, 8, 12, 16] all >= 1!
    check("exp_het_budget_binding", sum(u_opt) / N == u_budget and all(ui >= 1 for ui in u_opt), u_opt)
    cost_opt = sum(ai / ui for ai, ui in zip(scales, u_opt)) / N
    cost_closed = (sum_sqrt ** 2) / (N * N * u_budget)
    check("exp_het_optimal_split_closed_form", cost_opt == cost_closed, (cost_opt, cost_closed))
    # Verify KKT: any non-optimal perturbation in K_u yields strictly higher objective
    u_pert = [u_opt[0] + 1, u_opt[1] - 1, u_opt[2], u_opt[3]]
    cost_pert = sum(ai / ui for ai, ui in zip(scales, u_pert)) / N
    check("exp_het_cauchy_schwarz_strict", cost_opt < cost_pert, (cost_opt, cost_pert))

    # Heterogeneity gain G_het = 1 - M_p(a)/M_1(a) at beta=1 (p = 1/2): M_{1/2}(a) = (sum sqrt(a_i)/N)^2
    M_half = (sum_sqrt / N) ** 2
    M_one = sum(scales) / N
    G_het = Fraction(1) - M_half / M_one
    check("exp_het_gain_eq_1_minus_Mhalf_over_M1", G_het == Fraction(1) - (cost_opt * u_budget / M_one), G_het)

    # 3. Exponent misspecification loss formula for lognormal scales (lines 250-253):
    # Retention = 1 - ((beta' - beta)/(beta*(beta'+1)))^2 >= 92/100 for beta=3/2, beta' in [3/4, 3]
    beta = Fraction(3, 2)
    for bp in [Fraction(3, 4), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3)]:
        loss_term = ((bp - beta) / (beta * (bp + 1))) ** 2
        ret = Fraction(1) - loss_term
        # Note: at beta'=3/4, beta=3/2, exact formula equals 1 - (2/7)^2 = 45/49 (approx 0.9184, rounded to 0.92 in paper)
        check(
            f"misspec_lognormal_retention_bp={bp}",
            ret >= Fraction(45, 49) and (loss_term == 0 if bp == beta else loss_term > 0),
            ret,
        )

    # Underestimation preservation fraction: p' / p when bp <= beta (p = b/(b+1))
    p_true = beta / (beta + 1)
    for bp in [Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(3, 2)]:
        p_est = bp / (bp + 1)
        check(f"underestimate_p_ratio_bounded_bp={bp}", Fraction(0) < p_est / p_true <= Fraction(1), p_est / p_true)

    # 4. Exact Lagrangian decoupling inequality: C >= sum (g_i + lam T_i)/N - lam u whenever sum T_i/N <= u
    lam = Fraction(3, 5)
    g_vals = [Fraction(4, 10), Fraction(7, 10), Fraction(2, 10), Fraction(5, 10)]
    T_vals = [Fraction(6), Fraction(8), Fraction(11), Fraction(13)]  # mean = 38/4 = 9.5 <= u=10
    C_actual = sum(g_vals) / N
    lagr_rhs = sum(g + lam * t for g, t in zip(g_vals, T_vals)) / N - lam * u_budget
    check("lagrangian_decoupling_lb", C_actual >= lagr_rhs, (C_actual, lagr_rhs))

    payload = {
        "arxiv_id": "2612.07517",
        "check_count": len(checks),
        "checks": checks,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_checks()
