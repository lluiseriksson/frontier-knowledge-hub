"""Exact-Q verifier for arXiv:2612.07323 (Mean-Field Default Contagion with Common Jumps).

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

    # 1. Exact analytical moments of Remark density g_a(x) for even a in {6, 8, 10, 12} (a > 4)
    # g_a(x) = ((a-2)^(a/2)) / (2 * a^((a-2)/2) * |x|^(a+1)) on |x| >= sqrt((a-2)/a)
    # Note: Even powers and probabilities involve (x0)^2 = (a-2)/a, which is purely rational!
    for a in [6, 8, 10, 12]:
        m = a // 2  # integer!
        x0_sq = Fraction(a - 2, a)
        const_pref = (Fraction(a - 2) ** m) / (Fraction(2) * (Fraction(a) ** (m - 1)))
        # Verify normalization: 2 * const_pref * int_{x0}^inf x^{-(a+1)} dx = 2 * const_pref / (a * x0^a) = 2 * const_pref / (a * x0_sq^m)
        norm_integral = (Fraction(2) * const_pref) / (Fraction(a) * (x0_sq ** m))
        check(f"ga_normalization_a={a}", norm_integral == Fraction(1), norm_integral)

        # Variance (2nd moment): 2 * const_pref * int_{x0}^inf x^{-(a-1)} dx = 2 * const_pref / ((a-2) * x0_sq^(m-1))
        var_integral = (Fraction(2) * const_pref) / (Fraction(a - 2) * (x0_sq ** (m - 1)))
        check(f"ga_unit_variance_a={a}", var_integral == Fraction(1), var_integral)

        # Finite 4th moment: 2 * const_pref / ((a-4) * x0_sq^(m-2)) = (a-2)^2 / (a*(a-4))
        fourth_integral = (Fraction(2) * const_pref) / (Fraction(a - 4) * (x0_sq ** (m - 2)))
        expected_fourth = Fraction((a - 2) ** 2, a * (a - 4))
        check(f"ga_fourth_moment_exact_a={a}", fourth_integral == expected_fourth and fourth_integral > Fraction(1), fourth_integral)

        # Regular variation ratio F_-(c*z) / F_-(z) = c^{-a} on integer-squared z:
        z_sq = Fraction(9)  # z = 3 > x0
        for c in [Fraction(2), Fraction(3), Fraction(3, 2)]:
            # F_-(y) = (a-2)^m / (2 * a^m * y^(2m))
            def F_tail(y_sq):
                return (Fraction(a - 2) ** m) / (Fraction(2) * (Fraction(a) ** m) * (y_sq ** m))

            ratio = F_tail(c * c * z_sq) / F_tail(z_sq)
            check(f"tail_reg_var_a={a}_c={c}", ratio == Fraction(1) / (c ** a), ratio)

    # 2. Critical scaling rate kappa_N = (N / Delta_N) * p_N* trichotomy for a = 6 (a/2 - 1 = 2)
    # p_N* = c_tail * Delta_N^{a/2}, so kappa_N = c_tail * N * Delta_N^2
    c_tail = Fraction(16, 54)  # (4/6)^3 / 2 for a=6
    for tag, exp_N_pow in [("vanishing", 1), ("critical", 2), ("collapse", 3)]:
        vals = []
        for K in [10, 100, 1000]:
            if tag == "vanishing":
                N, delta = K, Fraction(1, K)
            elif tag == "critical":
                N, delta = K * K, Fraction(1, K)
            else:
                N, delta = K * K * K, Fraction(1, K)
            kappa_N = (Fraction(N) / delta) * c_tail * (delta ** 3)
            vals.append(kappa_N)
        if tag == "vanishing":
            check("kappa_vanishing_decays", vals[0] > vals[1] > vals[2] > 0, vals)
        elif tag == "critical":
            check("kappa_critical_constant", vals[0] == vals[1] == vals[2] == c_tail, vals)
        else:
            check("kappa_collapse_diverges", vals[0] < vals[1] < vals[2], vals)

    # 3. Correlation & variance decomposition (eq:correlation): sigma^2 = sigma_0^2 + sigma_1^2, rho^2 in [0, 1]
    for s0, s1 in [(Fraction(0), Fraction(2)), (Fraction(3, 4), Fraction(1)), (Fraction(2), Fraction(3, 2))]:
        sig_sq = s0 * s0 + s1 * s1
        rho_sq = (s0 * s0) / sig_sq
        one_m_rho_sq = Fraction(1) - rho_sq
        check(
            f"corr_var_decomp_s0={s0}_s1={s1}",
            Fraction(0) <= rho_sq < Fraction(1) and sig_sq * rho_sq == s0 * s0 and sig_sq * one_m_rho_sq == s1 * s1,
            rho_sq,
        )

    # 4. Heterogeneous default exposure pushforward T(x, u) = ((1-u)x, u) & discrete replacement law
    eps_floor = Fraction(1, 10)
    firms_x = [Fraction(2), Fraction(5, 2), Fraction(3), Fraction(3, 2)]
    exposures = [Fraction(1, 5), Fraction(2, 5), Fraction(3, 4), Fraction(9, 10)]  # <= 1 - 1/10 = 9/10
    total_before = sum(firms_x)
    firms_after = [(Fraction(1) - u) * x for x, u in zip(firms_x, exposures)]
    check(
        "default_pushforward_positive_contraction",
        all(eps_floor * x <= xa < x for x, xa in zip(firms_x, firms_after))
        and sum(firms_after) < total_before,
        (total_before, sum(firms_after)),
    )

    payload = {
        "arxiv_id": "2612.07323",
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
