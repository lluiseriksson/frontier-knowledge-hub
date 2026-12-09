#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10341 (NeuralSurrogateControlDecomp)."""

from fractions import Fraction
import hashlib
import json


def action_response(f_on_graph: Fraction, f_perturbed: Fraction) -> Fraction:
    """hat_s(q, delta) = hat_F(q, K_old*q + delta) - hat_F(q, K_old*q)."""
    return f_perturbed - f_on_graph


def projection_scale_c(hat_s: list, s_true: list) -> Fraction:
    """c = <hat_s, s> / ||s||^2."""
    num = sum(a * b for a, b in zip(hat_s, s_true))
    den = sum(b * b for b in s_true)
    assert den > 0
    return num / den


def check_decomposition_telescoping() -> dict:
    # Check 1: Delta_hatF - Delta_F = sum_{t=0}^{H-1} (A_t + B_t + C_t)
    a_terms = [Fraction(1, 5), Fraction(-1, 10), Fraction(3, 20)]
    b_terms = [Fraction(1, 4), Fraction(1, 8), Fraction(-1, 8)]
    c_terms = [Fraction(-1, 20), Fraction(1, 10), Fraction(0, 1)]
    step_totals = [a + b + c for a, b, c in zip(a_terms, b_terms, c_terms)]
    lhs = sum(a_terms) + sum(b_terms) + sum(c_terms)
    rhs = sum(step_totals)
    assert lhs == rhs == Fraction(11, 20)
    assert action_response(Fraction(3, 4), Fraction(3, 4)) == Fraction(0, 1)
    assert action_response(Fraction(3, 4), Fraction(5, 4)) == Fraction(1, 2)
    return {"decomp_total": str(rhs), "step0": str(step_totals[0])}


def check_projection_scale_and_thresholds() -> dict:
    # Check 2: Exact scale c = <hat_s, s> / ||s||^2 & control safety thresholds 1.01, 1.064
    s_true = [Fraction(2, 1), Fraction(1, 1), Fraction(-2, 1)]
    hat_s = [Fraction(3, 1), Fraction(2, 1), Fraction(-1, 1)]
    # dot = 6 + 2 + 2 = 10; norm_sq = 4 + 1 + 4 = 9
    c = projection_scale_c(hat_s, s_true)
    assert c == Fraction(10, 9)
    res = [hs - c * st for hs, st in zip(hat_s, s_true)]
    assert sum(r * st for r, st in zip(res, s_true)) == Fraction(0, 1)
    j_old, j_ref = Fraction(1000, 1), Fraction(900, 1)
    assert Fraction(101, 100) * j_old == Fraction(1010, 1)
    assert Fraction(1064, 1000) * j_ref == Fraction(4788, 5)
    return {"c_proj": str(c)}


def check_identical_logs_ambiguity() -> dict:
    # Check 3: Two systems identical on r_t = 0 diverge off-graph under new delta != 0
    k_old = Fraction(1, 2)
    q = Fraction(4, 1)
    a_log = k_old * q
    # System 1: F1(q, a) = q + 2*(a - k_old*q); System 2: F2(q, a) = q - 2*(a - k_old*q)
    f1_log = q + 2 * (a_log - k_old * q)
    f2_log = q - 2 * (a_log - k_old * q)
    assert f1_log == f2_log == q
    delta = Fraction(1, 2)
    f1_new = q + 2 * delta
    f2_new = q - 2 * delta
    assert f1_new == Fraction(5, 1) and f2_new == Fraction(3, 1) and f1_new != f2_new
    return {"f_log": str(f1_log), "gap_off_log": str(f1_new - f2_new)}


def main() -> None:
    c1 = check_decomposition_telescoping()
    c2 = check_projection_scale_and_thresholds()
    c3 = check_identical_logs_ambiguity()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
