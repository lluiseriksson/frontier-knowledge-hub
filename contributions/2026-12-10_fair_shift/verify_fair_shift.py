"""Exact zero-float verifier for arXiv:2612.09088 (Fair Shift Classifiers)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Equal Opportunity Delta_EO^(w) <= Equalized Odds Delta_EOD^(w) (eq:2, eq:3)
    # 2 classes y in {0, 1}, 2 demographic groups g in {0, 1}
    w_y = [Fraction(3, 5), Fraction(2, 5)]
    # P(yhat = c | Y = y, G = g) sums to 1 over c for each (y, g)
    p = {
        (0, 0): [Fraction(4, 5), Fraction(1, 5)],
        (0, 1): [Fraction(3, 4), Fraction(1, 4)],
        (1, 0): [Fraction(1, 6), Fraction(5, 6)],
        (1, 1): [Fraction(1, 3), Fraction(2, 3)],
    }
    for key, dist in p.items():
        assert sum(dist) == Fraction(1)
    delta_eo = sum(w_y[y] * abs(p[(y, 0)][y] - p[(y, 1)][y]) for y in range(2))
    delta_eod = sum(
        w_y[y] * sum(abs(p[(y, 0)][c] - p[(y, 1)][c]) for c in range(2))
        for y in range(2)
    )
    assert delta_eo <= delta_eod and delta_eo > 0
    # In binary prediction (C=2), sum_c |p0[c] - p1[c]| = 2*|p0[y] - p1[y]| => delta_eod == 2 * delta_eo!
    assert delta_eod == Fraction(2) * delta_eo
    checks_passed += 1

    # Check 2: Euclidean / chordal proxy of spherical weighted Fréchet objective minimization (eq:frechet_mean_definition)
    z_bar = [Fraction(3, 5), Fraction(4, 5)]
    v_i = [Fraction(4, 5), Fraction(3, 5)]
    alpha_e = Fraction(1, 3)
    # Convex minimizer on R^2 before normalization is (1 - alpha_e)*z_bar + alpha_e*v_i
    u_unc = [(Fraction(1) - alpha_e) * z_bar[k] + alpha_e * v_i[k] for k in range(2)]
    def weighted_loss(u: list[Fraction]) -> Fraction:
        d1 = sum((u[k] - z_bar[k]) ** 2 for k in range(2))
        d2 = sum((u[k] - v_i[k]) ** 2 for k in range(2))
        return (Fraction(1) - alpha_e) * d1 + alpha_e * d2

    l_opt = weighted_loss(u_unc)
    assert l_opt <= weighted_loss(z_bar) and l_opt <= weighted_loss(v_i)
    checks_passed += 1

    # Check 3: Pareto front non-dominance filter for accuracy vs fairness pairs (eq:7, eq:overall_training_objective)
    # Points (erm_loss, fair_loss) to minimize simultaneously
    candidates = [
        (Fraction(1, 2), Fraction(1, 10)),
        (Fraction(2, 5), Fraction(1, 5)),
        (Fraction(3, 5), Fraction(1, 4)),  # dominated by both!
        (Fraction(1, 4), Fraction(1, 2)),
    ]
    pareto = []
    for i, (e_i, f_i) in enumerate(candidates):
        dominated = any(
            j != i and e_j <= e_i and f_j <= f_i and (e_j < e_i or f_j < f_i)
            for j, (e_j, f_j) in enumerate(candidates)
        )
        if not dominated:
            pareto.append(i)
    assert pareto == [0, 1, 3]
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09088",
        "checks": checks_passed,
        "delta_eo": str(delta_eo),
        "delta_eod": str(delta_eod),
        "pareto_indices": pareto,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
