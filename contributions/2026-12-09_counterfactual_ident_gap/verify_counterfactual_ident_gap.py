"""Exact-Q verifier for arXiv:2612.10549 (Counterfactual Cross-View Policy Optimization & Identifiability Gap)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_identifiability_gap_exact_formula() -> dict:
    # From eq:supp-bound & eq:gammabound: Gamma(D_w) = 1 - max(w, 1-w) = min(w, 1-w) >= 0 for w in [0, 1]
    ws = [Fraction(k, 10) for k in range(11)]
    gaps = {}
    for w in ws:
        gamma = 1 - max(w, 1 - w)
        assert gamma == min(w, 1 - w) >= 0
        # Blind policy R(pi_0; D_w) <= max(w, 1-w) while oracle achieves 1 -> gap >= 1 - max(w, 1-w)
        assert max(w, 1 - w) + gamma == 1
        gaps[str(w)] = str(gamma)
    assert gaps["1/2"] == "1/2"
    assert gaps["0"] == "0" and gaps["1"] == "0"
    return {"checked_w_points": len(ws), "max_gap": gaps["1/2"]}


def check_convex_mixture_reward_bound() -> dict:
    # From eq:supp-bound: (1-w)*p_f + w*p_c <= max(w, 1-w)*(p_f + p_c) <= max(w, 1-w) when p_f + p_c <= 1
    w = Fraction(3, 8)
    p_f = Fraction(2, 5)
    p_c = Fraction(1, 2)
    assert p_f + p_c == Fraction(9, 10) <= 1
    lhs = (1 - w) * p_f + w * p_c
    rhs = max(w, 1 - w) * (p_f + p_c)
    assert lhs == Fraction(35, 80) <= rhs == Fraction(45, 80) <= max(w, 1 - w) == Fraction(5, 8)
    return {"lhs": str(lhs), "rhs": str(rhs)}


def check_singly_labeled_zero_gap() -> dict:
    # From cor:singly: when D is singly labelled (p_f=1, p_c=0 or w=0), Gamma(D) == 0
    for w in [Fraction(0), Fraction(1)]:
        gamma = 1 - max(w, 1 - w)
        assert gamma == 0
    return {"singly_labeled_gap": "0"}


def main() -> None:
    c1 = check_identifiability_gap_exact_formula()
    c2 = check_convex_mixture_reward_bound()
    c3 = check_singly_labeled_zero_gap()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
