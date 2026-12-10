"""Exact-Q verifier for arXiv:2612.09851 (GRPO inverse-volatility reweighting)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_grpo_scale_invariance_and_rloo() -> dict:
    # A^GRPO = (r - mean) / s is affine-invariant (a_i > 0, c_i in Q); RLOO & Dr.GRPO scale by a_i
    rewards = [Fraction(2, 5), Fraction(4, 5), Fraction(9, 5), Fraction(1, 1)]
    G = len(rewards)
    mean_r = sum(rewards) / G
    var_r = sum((r - mean_r) ** 2 for r in rewards) / G  # exact rational variance (s = sqrt(var_r))
    # Compare squared normalized advantages A^2 / var(r) to stay exact in Q!
    norm_sq_orig = [((r - mean_r) ** 2) / var_r for r in rewards]

    a = Fraction(7, 3)
    c = Fraction(-11, 4)
    rescaled = [a * r + c for r in rewards]
    mean_res = sum(rescaled) / G
    var_res = sum((r - mean_res) ** 2 for r in rescaled) / G
    norm_sq_res = [((r - mean_res) ** 2) / var_res for r in rescaled]
    assert norm_sq_orig == norm_sq_res

    # RLOO estimator scales linearly by a
    rloo_orig = [rewards[j] - (sum(rewards) - rewards[j]) / (G - 1) for j in range(G)]
    rloo_res = [rescaled[j] - (sum(rescaled) - rescaled[j]) / (G - 1) for j in range(G)]
    assert all(rloo_res[j] == a * rloo_orig[j] for j in range(G))
    return {"norm_sq_adv": [str(x) for x in norm_sq_orig], "affine_scale": str(a)}


def check_two_order_desk_gap() -> dict:
    # Corollary (cor:gap): C(theta) = a1 * theta^2 + a2 * (D - theta)^2
    # Desk optimum theta* = a2 * D / (a1 + a2), GRPO limit D/2
    # Exact relative excess cost (C(D/2) - C(theta*)) / C(theta*) == (a1 - a2)^2 / (4 * a1 * a2)
    cases = [
        (Fraction(1, 1), Fraction(1, 1), Fraction(10, 1)),
        (Fraction(1, 1), Fraction(9, 1), Fraction(6, 1)),
        (Fraction(3, 2), Fraction(7, 4), Fraction(5, 3)),
        (Fraction(100, 1), Fraction(1, 1), Fraction(12, 1)),
    ]
    ratios = []
    for a1, a2, D in cases:
        def desk_cost(th: Fraction) -> Fraction:
            return a1 * th * th + a2 * (D - th) * (D - th)

        th_star = (a2 * D) / (a1 + a2)
        c_star = desk_cost(th_star)
        c_grpo = desk_cost(D / 2)
        rel_gap = (c_grpo - c_star) / c_star
        expected = ((a1 - a2) ** 2) / (4 * a1 * a2)
        assert rel_gap == expected
        ratios.append(str(rel_gap))
    assert ratios[0] == "0"
    assert Fraction(ratios[1]) == Fraction(16, 9)
    return {"relative_desk_gaps": ratios}


def check_gaussian_higher_moments() -> dict:
    # E[a^3] = m^3 + 3 m s^2, E[a^4] = m^4 + 6 m^2 s^2 + 3 s^4, E[(1-a)^4] and E[a^2(1-a)^2]
    m = Fraction(2, 5)
    s = Fraction(3, 7)
    s2 = s * s
    s4 = s2 * s2
    Ea1 = m
    Ea2 = m * m + s2
    Ea3 = (m ** 3) + 3 * m * s2
    Ea4 = (m ** 4) + 6 * (m ** 2) * s2 + 3 * s4
    E_1ma4_formula = ((1 - m) ** 4) + 6 * ((1 - m) ** 2) * s2 + 3 * s4
    E_1ma4_binom = 1 - 4 * Ea1 + 6 * Ea2 - 4 * Ea3 + Ea4
    assert E_1ma4_formula == E_1ma4_binom

    E_a2_1ma2 = Ea2 - 2 * Ea3 + Ea4
    assert E_a2_1ma2 > 0
    return {"Ea4": str(Ea4), "E_1ma4": str(E_1ma4_formula), "E_a2_1ma2": str(E_a2_1ma2)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09851",
        "check_1_scale_blindness": check_grpo_scale_invariance_and_rloo(),
        "check_2_two_order_gap": check_two_order_desk_gap(),
        "check_3_gaussian_moments": check_gaussian_higher_moments(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
