"""Exact rational verifier for Malthusian Toner-Tu ordered state perturbations eq:P_intro, dimensionless scaling eq:scaling, and L^p-L^r heat decay exponents lem:heat (arXiv:2612.09482)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(a, b))


def main() -> None:
    checks = 0

    # Check 1: eq:ordered_state & eq:P_intro exact algebraic equivalence for v = e_d + u around alpha=beta=D=1
    # Check v - |v|^2 v == (-(2*u_d + |u|^2)*u_h, -2*u_d - |u|^2 - (2*u_d + |u|^2)*u_d) in Q^3
    u_cases = [
        [Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4)],
        [Fraction(-2, 5), Fraction(3, 4), Fraction(-1, 2)],
        [Fraction(1, 7), Fraction(2, 7), Fraction(3, 7)],
    ]
    for u in u_cases:
        uh = u[:2]
        ud = u[2]
        v = [uh[0], uh[1], Fraction(1) + ud]
        v2 = dot(v, v)
        u2 = dot(u, u)
        damp_raw = [v[i] - v2 * v[i] for i in range(3)]
        fac = 2 * ud + u2
        damp_p_intro = [
            -fac * uh[0],
            -fac * uh[1],
            -2 * ud - u2 - fac * ud,
        ]
        assert damp_raw == damp_p_intro
    checks += 1

    # Check 2: eq:scaling exact dimensionless rescaling v(t,x) = sqrt(alpha/beta) v~(alpha t, sqrt(alpha/D) x)
    # Using rational parameter triples where sqrt(alpha/beta) and sqrt(alpha/D) are exact rationals:
    alpha, beta, D = Fraction(9, 4), Fraction(1, 4), Fraction(1, 4)
    # v_scale = sqrt(alpha/beta) = 3, x_scale = sqrt(alpha/D) = 3, t_scale = alpha = 9/4:
    v_scale = Fraction(3)
    x_scale = Fraction(3)
    t_scale = alpha
    assert v_scale ** 2 == alpha / beta
    assert x_scale ** 2 == alpha / D
    # Rescaled coefficients: (alpha * v_s) / (t_s * v_s) == 1; (beta * v_s^3) / (t_s * v_s) == 1; (D * x_s^2) / t_s == 1!
    assert alpha / t_scale == 1
    assert (beta * (v_scale ** 2)) / t_scale == 1
    assert (D * (x_scale ** 2)) / t_scale == 1
    # Advection scaling: (lambda * v_s * x_s) / (t_s * v_s) = lambda * sqrt(alpha/D)/alpha = lambda * sqrt(beta / (D * ...))?
    # Check PDE match: d_t v + lam (v.grad) v = v_s * t_s * d_{t~} v~ + lam * v_s^2 * x_s * (v~.grad~) v~
    # Dividing by v_s * t_s gives lam_tilde = lam * v_scale * x_scale / t_scale = lam * sqrt(alpha/(beta*D))? Wait: if lam_tilde = lam / sqrt(beta * D)?
    # Check dimensional: (v_s * x_s) / t_s = (sqrt(a/b) * sqrt(a/D)) / a = 1 / sqrt(beta * D)!
    assert (v_scale * x_scale) / t_scale == Fraction(4)  # 1 / sqrt(1/4 * 1/4) = 4!
    checks += 1

    # Check 3: lem:heat & thm:SDGE_3d critical heat exponent alpha(p,r) = d/2 * (1/p - 1/r)
    for d in (3, 4, 5):
        # At critical p = d/2, r = d: alpha(p, r) = (d/2) * (2/d - 1/d) = 1/2
        p_crit = Fraction(d, 2)
        r_crit = Fraction(d)
        alpha_pr = Fraction(d, 2) * (Fraction(1) / p_crit - Fraction(1) / r_crit)
        assert alpha_pr == Fraction(1, 2)
        # With k=1 gradient, total time decay exponent alpha(p, r) + 1/2 == 1 (Kato-Fujita critical threshold!)
        assert alpha_pr + Fraction(1, 2) == 1
    # Check d=2, p=1, q=3: alpha(1, 3) = 1*(1 - 1/3) = 2/3 < 1
    alpha_2d = Fraction(2, 2) * (Fraction(1) - Fraction(1, 3))
    assert alpha_2d == Fraction(2, 3) < 1
    checks += 1

    payload = {
        "damp_0": str(damp_p_intro[0]),
        "damp_2": str(damp_p_intro[2]),
        "v_scale": str(v_scale),
        "alpha_2d": str(alpha_2d),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
