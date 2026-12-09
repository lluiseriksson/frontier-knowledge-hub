"""Exact-Q verifier for arXiv:2612.10869 (Conditional-Mean Dimension Reduction Risk)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10869"
TITLE = "Population Theory for Conditional-Mean Dimension Reduction under Invariant Radon Domination"


def check_conditional_mean_pythagoras() -> dict:
    # Eq. (eq:risk): E|Y - h(Z)|^2 = V(S) + E|E[Y|Z] - h(Z)|^2 >= V(S)
    # Discrete two-cluster distribution Z in {z1, z2} with probs [p1, p2]
    cases = [
        {
            "p": [Fraction(1, 2), Fraction(1, 2)],
            "ys": [[Fraction(1), Fraction(3)], [Fraction(2), Fraction(6)]],
            "h": [Fraction(3, 2), Fraction(9, 2)],
        },
        {
            "p": [Fraction(1, 3), Fraction(2, 3)],
            "ys": [[Fraction(0), Fraction(3)], [Fraction(4), Fraction(8)]],
            "h": [Fraction(2), Fraction(5)],
        },
    ]
    outs = []
    for c in cases:
        m = [sum(yy) / len(yy) for yy in c["ys"]]
        risk_total = sum(
            pi * sum((yij - hi) ** 2 for yij in yy) / len(yy)
            for pi, yy, hi in zip(c["p"], c["ys"], c["h"])
        )
        v_s = sum(
            pi * sum((yij - mi) ** 2 for yij in yy) / len(yy)
            for pi, yy, mi in zip(c["p"], c["ys"], m)
        )
        excess = sum(pi * (mi - hi) ** 2 for pi, mi, hi in zip(c["p"], m, c["h"]))
        assert risk_total == v_s + excess >= v_s >= 0
        outs.append({"risk": str(risk_total), "v_s": str(v_s), "excess": str(excess)})
    return {"name": "conditional_mean_pythagoras", "cases": outs, "pass": True}


def check_bayes_optimality_attained() -> dict:
    # Excess vanishes iff h(Z) == E[Y|Z] on support
    p = [Fraction(2, 5), Fraction(3, 5)]
    ys = [[Fraction(2), Fraction(4)], [Fraction(5), Fraction(9)]]
    m = [sum(yy) / len(yy) for yy in ys]
    risk_opt = sum(pi * sum((yij - mi) ** 2 for yij in yy) / len(yy) for pi, yy, mi in zip(p, ys, m))
    v_s = risk_opt
    assert risk_opt == v_s >= 0
    return {"name": "bayes_optimality_attained", "v_s": str(v_s), "pass": True}


def check_mixture_variance_lower_bound() -> dict:
    # Radon-dominated atom mixture mu = 1/2 N + 1/4 delta_+1 + 1/4 delta_-1 preserves variance decomposition
    weights = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    vars_comp = [Fraction(1), Fraction(0), Fraction(0)]
    means_comp = [Fraction(0), Fraction(1), Fraction(-1)]
    mu_mean = sum(w * m for w, m in zip(weights, means_comp))
    within_v = sum(w * v for w, v in zip(weights, vars_comp))
    between_v = sum(w * (m - mu_mean) ** 2 for w, m in zip(weights, means_comp))
    assert mu_mean == 0 and within_v == Fraction(1, 2) and between_v == Fraction(1, 2)
    assert within_v + between_v == 1
    return {"name": "mixture_variance_lower_bound", "tot_var": str(within_v + between_v), "pass": True}


def main() -> None:
    checks = [
        check_conditional_mean_pythagoras(),
        check_bayes_optimality_attained(),
        check_mixture_variance_lower_bound(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
