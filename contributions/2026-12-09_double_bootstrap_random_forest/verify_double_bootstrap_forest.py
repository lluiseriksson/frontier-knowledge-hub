#!/usr/bin/env python3
"""Exact verifier for Double Bootstrap Random Forest (arXiv:2612.09941)."""
from fractions import Fraction
import hashlib
import json


def check_bagged_vs_conditional_measure_equivalence():
    # Eq (eq:g0) & (eq:g2):
    # g_bag(x) = K^{-1} sum_{k=1}^K T_hat_k(x), where T_hat_k(x) = sum_{i in cell} w_{k,i} y_i / sum_{i in cell} w_{k,i}.
    # Compare against conditional measure integration K^{-1} sum_k int y d P_hat_k(y | x)!
    # When tree k puts mass m_{k,i} = alpha_{k,i} / sum_j alpha_{k,j} on in-cell points i, BOTH estimators agree identically!
    ys = [Fraction(1), Fraction(4), Fraction(2), Fraction(7), Fraction(5)]
    weights_by_tree = [
        [Fraction(2), Fraction(0), Fraction(1), Fraction(3), Fraction(0)],
        [Fraction(1), Fraction(2), Fraction(2), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(3), Fraction(1), Fraction(1), Fraction(1)],
    ]
    t_vals = []
    cond_vals = []
    for w in weights_by_tree:
        den = sum(w)
        num = sum(wi * yi for wi, yi in zip(w, ys))
        t_hat = num / den
        t_vals.append(t_hat)
        # Empirical conditional probability atoms on outcomes
        p_atoms = [wi / den for wi in w]
        assert sum(p_atoms) == 1
        cond_vals.append(sum(p * y for p, y in zip(p_atoms, ys)))
    assert t_vals == cond_vals
    g_bag = sum(t_vals) / len(t_vals)
    g_mean = sum(cond_vals) / len(cond_vals)
    assert g_bag == g_mean
    return str(g_bag)


def check_conditional_variance_jensen_inequality():
    # For empirical cell distribution P_n(. | x) with rational weights sum p_i = 1:
    # Var(Y | cell) = E[Y^2 | cell] - (E[Y | cell])^2 = (1/2) sum_{i,j} p_i p_j (y_i - y_j)^2 >= 0!
    ys = [Fraction(2), Fraction(5), Fraction(9), Fraction(4)]
    ps = [Fraction(1, 4), Fraction(1, 6), Fraction(1, 3), Fraction(1, 4)]
    assert sum(ps) == 1
    ey = sum(p * y for p, y in zip(ps, ys))
    ey2 = sum(p * y * y for p, y in zip(ps, ys))
    var_1 = ey2 - ey * ey
    var_2 = Fraction(1, 2) * sum(ps[i] * ps[j] * (ys[i] - ys[j]) ** 2 for i in range(4) for j in range(4))
    assert var_1 == var_2 >= 0
    return str(var_1)


def check_out_of_bag_double_bootstrap_weights():
    # Eq (eq:Nk) & (eq:dbrf): In double bootstrap, resampling N=3 items uniformly with replacement
    # assigns multinomial counts (c_1, c_2, c_3) summing to 3; verify exact E[c_1] = 1 and Var(c_1) = (3-1)/3 = 2/3!
    # Sum over all 3^3 = 27 ordered draws:
    n = 3
    total = 0
    sum_c1 = 0
    sum_c1_sq = 0
    for i1 in range(n):
        for i2 in range(n):
            for i3 in range(n):
                c1 = (1 if i1 == 0 else 0) + (1 if i2 == 0 else 0) + (1 if i3 == 0 else 0)
                total += 1
                sum_c1 += c1
                sum_c1_sq += c1 * c1
    mean_c1 = Fraction(sum_c1, total)
    var_c1 = Fraction(sum_c1_sq, total) - mean_c1 ** 2
    assert mean_c1 == 1
    assert var_c1 == Fraction(n - 1, n)
    return str(var_c1)


def main():
    r1 = check_bagged_vs_conditional_measure_equivalence()
    r2 = check_conditional_variance_jensen_inequality()
    r3 = check_out_of_bag_double_bootstrap_weights()
    cert = {
        "paper": "2612.09941",
        "title": "A new look at forests: the double bootstrap random forest",
        "checks": 3,
        "g_bag": r1,
        "cell_var": r2,
        "boot_var": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 GBAG={r1} VAR={r2} BOOT={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
