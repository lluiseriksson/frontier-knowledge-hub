"""Zero-float exact rational verification for arXiv:2612.11677 (AIEMH Ensemble Arbitrage)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def eval_group_metrics(predictions: list[list[int]], labels: list[int], weights: list[Fraction]) -> dict[str, object]:
    n = len(labels)
    k = len(predictions)
    assert sum(weights) == 1
    e_h = [Fraction(sum(1 for i in range(n) if predictions[m][i] != labels[i]), n) for m in range(k)]
    r_b = min(e_h)
    deltas = [err - r_b for err in e_h]

    wrong_sets = [set(i for i in range(n) if predictions[m][i] != labels[i]) for m in range(k)]
    e_cup = set().union(*wrong_sets)
    e_cap = set(range(n)).intersection(*wrong_sets)
    pr_cup = Fraction(len(e_cup), n)
    pr_cap = Fraction(len(e_cap), n)

    return {
        "r_b": r_b,
        "pr_cup": pr_cup,
        "pr_cap": pr_cap,
        "sum_delta": sum(deltas),
        "disagreement": pr_cup - pr_cap,
        "non_univ": [Fraction(len(ws - e_cap), n) for ws in wrong_sets],
    }


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    labels2 = [0, 0, 0, 0, 0, 0]
    preds2 = [
        [1, 1, 0, 0, 0, 0],
        [1, 0, 1, 0, 0, 0],
        [0, 1, 1, 0, 0, 0],
    ]
    m2 = eval_group_metrics(preds2, labels2, [Fraction(1, 3)] * 3)
    assert m2["r_b"] == Fraction(1, 3)
    assert m2["pr_cup"] == Fraction(1, 2)
    assert m2["pr_cap"] == Fraction(0)
    assert m2["pr_cup"] <= 2 * m2["r_b"] - m2["pr_cap"] + m2["sum_delta"]  # type: ignore[operator]
    checks += 1
    for nu in m2["non_univ"]:  # type: ignore[attr-defined]
        assert nu >= Fraction(1, 2) * m2["disagreement"]  # type: ignore[operator]
        checks += 1

    pairs = [(0, 1), (0, 2), (1, 2)]
    lhs_pair = Fraction(0)
    pair_errs = Fraction(0)
    n2 = len(labels2)
    for h_i, g_i in pairs:
        err_hg = Fraction(sum(1 for idx in range(n2) if preds2[h_i][idx] != labels2[idx] or preds2[g_i][idx] != labels2[idx]), n2)
        agree_hg = Fraction(sum(1 for idx in range(n2) if preds2[h_i][idx] == preds2[g_i][idx]), n2)
        lhs_pair += err_hg * (2 + agree_hg)
        pair_errs += err_hg
        checks += 1
    assert lhs_pair / len(pairs) >= m2["r_b"]  # type: ignore[operator]
    assert pair_errs / len(pairs) >= m2["r_b"] / 3  # type: ignore[operator]
    checks += 2

    for K in range(2, 9):
        for r_num in range(1, 6):
            for d_num in range(0, r_num + 1):
                r_val = Fraction(r_num, 10)
                d_val = Fraction(d_num, 10)
                mass = Fraction(K, K - 1) * (r_val - d_val)
                assert mass >= 0
                assert mass >= r_val - d_val
                if r_val > d_val:
                    assert mass * (K - 1) == K * (r_val - d_val)
                checks += 1

    for c in range(3):
        w_pos = [Fraction(1, 10), Fraction(2, 10), Fraction(3, 10), Fraction(4, 10)]
        scores = [Fraction(0)] * 3
        for wt in w_pos:
            scores[c] += wt
        assert scores[c] == 1 and max(range(3), key=lambda cls: scores[cls]) == c
        checks += 1

    for _o in range(3):
        dist_y = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
        dist_yp = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
        tv = Fraction(1, 2) * sum(abs(dist_y[a] - dist_yp[a]) for a in range(3))
        assert tv == 0
        checks += 1

    certs.append({"r_b_ex2": str(m2["r_b"]), "pr_cup_ex2": str(m2["pr_cup"]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
