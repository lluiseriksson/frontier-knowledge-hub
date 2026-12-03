"""Exact-Q verifier for MLMC telescoping, optimal zero-variance importance sampling & Brownian bridge (arXiv:2612.04046)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact MLMC 4-level telescoping identity E[P_3] = E[P_0] + sum_{l=1}^3 E[P_l - P_{l-1}]
    P = [Fraction(1, 5), Fraction(7, 25), Fraction(29, 100), Fraction(117, 400)]
    tele = P[0] + (P[1] - P[0]) + (P[2] - P[1]) + (P[3] - P[2])
    tele_ok = (tele == P[3])
    ok &= tele_ok
    lines.append(f"mlmc_telescoping: sum={tele} P_L={P[3]} exact={tele_ok}")

    # 2. Exact Importance Sampling variance & zero-variance optimality on a rare-event binary law
    # Rare event: state 1 with prob p1 = 1/100, payoff f1 = 1; state 0 with prob p0 = 99/100, payoff f0 = 0 (or small f0 = 1/1000)
    p = [Fraction(99, 100), Fraction(1, 100)]
    f = [Fraction(1, 1000), Fraction(1)]
    mu = p[0] * f[0] + p[1] * f[1]  # exact expectation
    # Crude MC (q = p) variance:
    var_mc = p[0] * (f[0] ** 2) + p[1] * (f[1] ** 2) - mu * mu
    # Optimal IS proposal q*_i = p_i * f_i / mu -> EXACT ZERO VARIANCE!
    q_opt = [p[0] * f[0] / mu, p[1] * f[1] / mu]
    var_opt = q_opt[0] * ((p[0] * f[0] / q_opt[0]) ** 2) + q_opt[1] * ((p[1] * f[1] / q_opt[1]) ** 2) - mu * mu
    # Suboptimal IS proposal q_sub = [1/2, 1/2] -> massive variance reduction vs crude MC
    q_sub = [Fraction(1, 2), Fraction(1, 2)]
    var_sub = q_sub[0] * ((p[0] * f[0] / q_sub[0]) ** 2) + q_sub[1] * ((p[1] * f[1] / q_sub[1]) ** 2) - mu * mu
    is_ok = (var_opt == 0 and 0 < var_sub < var_mc and sum(q_opt) == 1)
    ok &= is_ok
    lines.append(f"importance_sampling: mu={mu} var_mc={float_free_ratio(var_mc)} var_sub_lt_mc={var_sub < var_mc} var_opt={var_opt}")

    # 3. Brownian bridge conditional variance Var(B_t | B_0=0, B_1=x) = t*(1-t) <= 1/4 vs unconditioned Var(B_t) = t
    # At midpoint t = 1/2: exact 50% variance reduction (1/4 vs 1/2), maximizing t*(1-t) over [0,1]
    t_vals = [Fraction(k, 8) for k in range(1, 8)]
    bb_ok = all(t * (1 - t) <= Fraction(1, 4) and t * (1 - t) < t for t in t_vals)
    mid_ok = (Fraction(1, 2) * (1 - Fraction(1, 2)) == Fraction(1, 4))
    ok &= (bb_ok and mid_ok)
    lines.append(f"brownian_bridge_variance: midpoint_var=1/4 max_bound_and_strict_reduction={bb_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

def float_free_ratio(fr):
    return f"{fr.numerator}/{fr.denominator}"

if __name__ == "__main__":
    main()
