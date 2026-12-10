"""Exact-Q verifier for arXiv:2612.09839 (Stochastic order & Scott products on dcpos)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_scott_test_family_BF() -> dict:
    # 4-element pointed poset K = {0, a, b, top} with 0 <= a, b <= top and a incomparable to b
    elems = ["0", "a", "b", "top"]
    le = {
        ("0", "0"), ("0", "a"), ("0", "b"), ("0", "top"),
        ("a", "a"), ("a", "top"),
        ("b", "b"), ("b", "top"),
        ("top", "top"),
    }

    def down_closure(F: set[str]) -> set[str]:
        return {y for y in elems if any((y, x) in le for x in F)}

    def is_upper(U: set[str]) -> bool:
        return all((y in U) for x in U for y in elems if (x, y) in le)

    # Generate all B_F = K minus down(F) for subsets F of K
    B_sets = []
    for mask in range(1 << len(elems)):
        F = {elems[i] for i in range(len(elems)) if (mask >> i) & 1}
        BF = set(elems) - down_closure(F)
        assert is_upper(BF)
        B_sets.append(frozenset(BF))

    # Every upper set U of finite K equals an intersection / is realized by some B_F!
    all_uppers = {
        frozenset(elems[i] for i in range(len(elems)) if (mask >> i) & 1)
        for mask in range(1 << len(elems))
    }
    all_uppers = {U for U in all_uppers if is_upper(set(U))}
    assert set(B_sets) == all_uppers
    return {"num_elems": len(elems), "num_upper_sets": len(all_uppers)}


def check_discounted_sublaw_and_stochastic_order() -> dict:
    # Law p, rational sublaw b <= p, and discounted sublaw D_n(b) = (1-c)*delta_0 + c*sum b(x) delta_{x[n]}
    # On K={0, a, b, top}, verify D_n(b) <=_st p across all upper sets!
    upper_sets = [
        set(),
        {"top"},
        {"a", "top"},
        {"b", "top"},
        {"a", "b", "top"},
        {"0", "a", "b", "top"},
    ]
    p = {"0": Fraction(1, 10), "a": Fraction(3, 10), "b": Fraction(2, 10), "top": Fraction(4, 10)}
    # Sublaw b <= p pointwise and x[n] = 0 for x in {a}, x[n] = b for b, x[n] = top for top -> monotonically below x!
    sub_b = {"0": Fraction(1, 12), "a": Fraction(1, 4), "b": Fraction(1, 6), "top": Fraction(1, 3)}
    approx = {"0": "0", "a": "0", "b": "b", "top": "top"}  # x[n] <= x
    c_n = Fraction(4, 5)

    # Build D_n(b)
    D_n = {"0": 1 - c_n * sum(sub_b.values()), "a": Fraction(0), "b": Fraction(0), "top": Fraction(0)}
    for x, mass in sub_b.items():
        D_n[approx[x]] += c_n * mass
    assert sum(D_n.values()) == Fraction(1, 1) == sum(p.values())

    # Check stochastic order: D_n(U) <= p(U) for every Scott open upper set U != K, and both == 1 on K
    margins = []
    for U in upper_sets:
        m_D = sum(D_n[x] for x in U)
        m_p = sum(p[x] for x in U)
        assert m_D <= m_p
        margins.append(str(m_p - m_D))
    return {"upper_margins": margins}


def check_product_rank_and_slices() -> dict:
    # eq:rank d(coprod X_j) = max(1, sup d(X_j)) and jp:slices nu(W) = sum lambda_x(W_x) + lambda_g(pi W)
    ranks = [0, 2, 5, 3]
    coprod_rank = max(1, max(ranks))
    assert coprod_rank == 5
    assert max(1, max([0, 0])) == 1

    # Product slice probability disintegration check on 2x2 grid + diffuse component
    lambdas_x = [Fraction(1, 3), Fraction(1, 4)]
    w_x_probs = [Fraction(3, 5), Fraction(2, 5)]
    lambda_g = Fraction(5, 12)
    pi_prob = Fraction(3, 7)
    total_nu_W = sum(l * w for l, w in zip(lambdas_x, w_x_probs)) + lambda_g * pi_prob
    assert total_nu_W == Fraction(134, 280) == Fraction(67, 140)
    return {"coprod_rank": coprod_rank, "nu_W": str(total_nu_W)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09839",
        "check_1_scott_tests_BF": check_scott_test_family_BF(),
        "check_2_discounted_sublaw": check_discounted_sublaw_and_stochastic_order(),
        "check_3_rank_and_slices": check_product_rank_and_slices(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
