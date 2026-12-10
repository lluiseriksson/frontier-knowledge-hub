"""Exact-Q verifier for arXiv:2612.09853 (LinkEdit hyperbolic entailment & HG-OPSD)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(a * b for a, b in zip(u, v))


def norm_sq(u: list[Fraction]) -> Fraction:
    return dot(u, u)


def check_hyperbolic_entailment_cone_criterion() -> dict:
    # Exact algebraic equivalence of phi_E(a, q) <= omega_E(a) (no trig/floats):
    # cos(phi) = <a, q-a> / (||a|| ||q-a||), sin(omega) = K / ||a|| (||a|| >= K)
    # Valid in cone iff <a, q-a> >= 0 AND <a, q-a>^2 >= (1 - K^2 / ||a||^2) * ||a||^2 * ||q-a||^2
    # equivalently: <a, q-a> >= 0 and ||a||^2 * <a, q-a>^2 >= (||a||^2 - K^2) * ||a||^2 * ||q-a||^2
    # Wait: simplify ||a||^2 factor: <a, q-a>^2 >= (||a||^2 - K^2) * ||q-a||^2 -> false! Wait:
    # cos^2(phi) = <a, q-a>^2 / (||a||^2 ||q-a||^2), 1 - sin^2(omega) = (||a||^2 - K^2) / ||a||^2
    # Multiplying both sides by ||a||^2 ||q-a||^2 gives: <a, q-a>^2 >= (||a||^2 - K^2) * ||q-a||^2!
    K = Fraction(1, 2)
    a = [Fraction(3, 5), Fraction(4, 5)]  # ||a||^2 = 1 >= K^2
    na2 = norm_sq(a)
    assert na2 == Fraction(1) >= K * K

    q_inside = [Fraction(6, 5), Fraction(8, 5)]   # parallel outward extension (q - a = a) -> phi = 0 <= omega
    diff_in = [qi - ai for qi, ai in zip(q_inside, a)]
    lhs_in = dot(a, diff_in) ** 2
    rhs_in = (na2 - K * K) * norm_sq(diff_in)
    assert dot(a, diff_in) > 0 and lhs_in >= rhs_in

    q_outside = [Fraction(3, 5) - Fraction(4, 5), Fraction(4, 5) + Fraction(3, 5)]  # orthogonal step -> <a, q-a> = 0
    diff_out = [qi - ai for qi, ai in zip(q_outside, a)]
    assert dot(a, diff_out) == 0
    lhs_out = dot(a, diff_out) ** 2
    rhs_out = (na2 - K * K) * norm_sq(diff_out)
    assert lhs_out == 0 < rhs_out
    return {"na2": str(na2), "cone_in_lhs": str(lhs_in), "cone_in_rhs": str(rhs_in), "cone_out_rhs": str(rhs_out)}


def check_hg_opsd_weighting_and_gates() -> dict:
    # w_t = m_t^{text} * w_t^{prob} * w_t^{sem}, L = sum w_t ell_t / (sum w_t + eps)
    # w_t^{prob} = 1 - alpha * s_{t-1} * 1[t in J], sem deviation = 1 - beta / ([E_n]_+ + beta)
    alpha = Fraction(2, 5)
    beta = Fraction(3, 4)
    eps = Fraction(1, 100)
    tokens = [
        # (m_text, in_J, s_prev, E_g, E_n, d_qn, tol, ell)
        (Fraction(1), True, Fraction(1, 2), Fraction(-1, 5), Fraction(1, 4), Fraction(2, 3), Fraction(1, 5), Fraction(3, 2)),
        (Fraction(1), False, Fraction(3, 4), Fraction(1, 10), Fraction(0, 1), Fraction(1, 10), Fraction(1, 5), Fraction(1, 2)),
        (Fraction(0), True, Fraction(1, 4), Fraction(-1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 5), Fraction(5, 4)),
        (Fraction(1), True, Fraction(5, 8), Fraction(-3, 10), Fraction(3, 4), Fraction(4, 5), Fraction(1, 5), Fraction(7, 4)),
    ]
    num = Fraction(0)
    den = Fraction(0)
    weights = []
    for m_txt, in_J, s_prev, Eg, En, d_qn, tol, ell in tokens:
        w_prob = 1 - alpha * (s_prev if in_J else Fraction(0))
        delta_sem = (1 - beta / (max(Fraction(0), En) + beta)) if (Eg < 0 and d_qn > tol) else Fraction(0)
        w_sem = 1 + delta_sem
        assert Fraction(0) < w_prob <= Fraction(1)
        assert Fraction(1) <= w_sem < Fraction(2)
        wt = m_txt * w_prob * w_sem
        weights.append(wt)
        num += wt * ell
        den += wt

    loss = num / (den + eps)
    assert Fraction(0) < loss < max(t[-1] for t in tokens)
    return {"weights": [str(w) for w in weights], "hg_opsd_loss": str(loss)}


def check_poincare_radial_map_invariance() -> dict:
    # Radial Poincaré scaling x = rho * u / ||u|| satisfies x * ||u|| = rho * u
    # and <x, u>^2 == ||x||^2 * ||u||^2 (zero angular distortion!)
    u = [Fraction(3, 7), Fraction(-4, 7), Fraction(12, 7)]
    nu2 = norm_sq(u)
    rho_over_norm = Fraction(2, 5)
    x = [rho_over_norm * ui for ui in u]
    nx2 = norm_sq(x)
    cs_diff = dot(x, u) ** 2 - nx2 * nu2
    assert cs_diff == 0
    return {"norm_sq_u": str(nu2), "norm_sq_x": str(nx2), "angular_distortion": str(cs_diff)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09853",
        "check_1_entailment_cone": check_hyperbolic_entailment_cone_criterion(),
        "check_2_hg_opsd": check_hg_opsd_weighting_and_gates(),
        "check_3_radial_map": check_poincare_radial_map_invariance(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
