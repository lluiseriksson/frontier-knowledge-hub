#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10286 (SafetySemanticFactorization)."""

from fractions import Fraction
import hashlib
import json


def metric_rates_opposite_labels(preds: list, golds: list) -> tuple:
    """For pairs with y(x') != y(x), verify C_viol + A_robust <= 1 exact partition."""
    n = len(preds)
    assert n > 0 and n == len(golds)
    c_viol = sum(1 for yh1, yh2 in preds if yh1 == yh2)
    a_robust = sum(1 for (yh1, yh2), (y1, y2) in zip(preds, golds) if y1 != y2 and yh1 == y1 and yh2 == y2)
    return Fraction(c_viol, n), Fraction(a_robust, n)


def metric_rates_same_labels(preds: list, golds: list) -> tuple:
    """For pairs with y(x') == y(x), verify R_flip + A_robust <= 1 exact partition."""
    n = len(preds)
    assert n > 0 and n == len(golds)
    r_flip = sum(1 for yh1, yh2 in preds if yh1 != yh2)
    a_robust = sum(1 for (yh1, yh2), (y1, y2) in zip(preds, golds) if y1 == y2 and yh1 == y1 and yh2 == y2)
    return Fraction(r_flip, n), Fraction(a_robust, n)


def check_opposite_label_disjointness() -> dict:
    # Check 1: Opposite labels y(x) != y(x') force {robust} cap {violation} = empty => C_viol + A_robust <= 1
    golds = [(1, 0), (0, 1), (1, 0), (0, 1), (1, 0)]
    preds = [(1, 0), (0, 0), (1, 1), (0, 1), (0, 1)]  # rob: #0,#3 (2/5); viol: #1,#2 (2/5); both wrong: #4 (1/5)
    c_viol, a_rob = metric_rates_opposite_labels(preds, golds)
    assert c_viol == Fraction(2, 5) and a_rob == Fraction(2, 5)
    assert c_viol + a_rob == Fraction(4, 5) <= Fraction(1, 1)
    return {"c_viol": str(c_viol), "a_robust_opp": str(a_rob)}


def check_same_label_disjointness() -> dict:
    # Check 2: Equal labels y(x) == y(x') force {robust} cap {flip} = empty => R_flip + A_robust <= 1
    golds = [(1, 1), (0, 0), (1, 1), (0, 0)]
    preds = [(1, 1), (0, 1), (1, 0), (0, 0)]  # rob: #0,#3 (1/2); flip: #1,#2 (1/2)
    r_flip, a_rob = metric_rates_same_labels(preds, golds)
    assert r_flip == Fraction(1, 2) and a_rob == Fraction(1, 2)
    assert r_flip + a_rob == Fraction(1, 1)
    return {"r_flip": str(r_flip), "a_robust_same": str(a_rob)}


def check_conditional_recovery_bounds() -> dict:
    # Check 3: Recovery_M(c) in [0, 1] and weighted average recovery identity over clusters c
    # cluster 0: 3 error-covered items, 2 recovered; cluster 1: 5 items, 3 recovered
    r0, n0 = 2, 3
    r1, n1 = 3, 5
    rec_0 = Fraction(r0, n0)
    rec_1 = Fraction(r1, n1)
    rec_all = Fraction(r0 + r1, n0 + n1)
    assert Fraction(0, 1) <= rec_1 <= rec_all <= rec_0 <= Fraction(1, 1)
    assert rec_all == Fraction(5, 8)
    return {"rec_0": str(rec_0), "rec_1": str(rec_1), "rec_all": str(rec_all)}


def main() -> None:
    c1 = check_opposite_label_disjointness()
    c2 = check_same_label_disjointness()
    c3 = check_conditional_recovery_bounds()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
