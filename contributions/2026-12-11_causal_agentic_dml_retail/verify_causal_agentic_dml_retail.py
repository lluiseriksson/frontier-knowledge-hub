"""Exact zero-float verifier for arXiv:2612.15411 (Causal Agentic Framework & DML Refutation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Robinson / Double-ML orthogonal moment score E[(Y_tilde - tau*T_tilde)*T_tilde] == 0 (eq:tau-star, eq:moment)
    # Dataset with holiday confounder X in {0, 1}: true structural treatment effect tau = 2,
    # baseline l(x) = 3 + 10*x, propensity m(x) = (1 + 2*x)/4, residual T_tilde = T - m(X), Y_tilde = Y - l(X)
    rows = [
        (0, Fraction(0), Fraction(3), Fraction(1, 2)),
        (0, Fraction(1), Fraction(5), Fraction(1, 2)),
        (1, Fraction(0), Fraction(13), Fraction(1, 4)),
        (1, Fraction(1), Fraction(15), Fraction(3, 4)),
    ]
    #Wait check exact conditional expectations: on X=0 (prob 1/2 each for T=0,1): E[Y|X=0]=4, E[T|X=0]=1/2.
    # On X=1 (T=0 prob 1/4, T=1 prob 3/4): E[T|X=1]=3/4, E[Y|X=1] = 1/4*13 + 3/4*15 = 14.5 = 29/2!
    rows_w = [
        (0, Fraction(0), Fraction(3), Fraction(1, 4), Fraction(4), Fraction(1, 2)),
        (0, Fraction(1), Fraction(5), Fraction(1, 4), Fraction(4), Fraction(1, 2)),
        (1, Fraction(0), Fraction(13), Fraction(1, 8), Fraction(29, 2), Fraction(3, 4)),
        (1, Fraction(1), Fraction(15), Fraction(3, 8), Fraction(29, 2), Fraction(3, 4)),
    ]
    num = sum(w * (y - lx) * (t - mx) for _, t, y, w, lx, mx in rows_w)
    den = sum(w * (t - mx) ** 2 for _, t, y, w, lx, mx in rows_w)
    tau_dml = num / den
    assert tau_dml == Fraction(2)
    # Orthogonality score equals 0 at tau_dml
    score = sum(w * ((y - lx) - tau_dml * (t - mx)) * (t - mx) for _, t, y, w, lx, mx in rows_w)
    assert score == Fraction(0)
    checks_passed += 1

    # Check 2: Naive correlation bias vs exact backdoor adjustment (eq:backdoor)
    e_y_t1 = sum(w * y for _, t, y, w, _, _ in rows_w if t == 1) / sum(w for _, t, _, w, _, _ in rows_w if t == 1)
    e_y_t0 = sum(w * y for _, t, y, w, _, _ in rows_w if t == 0) / sum(w for _, t, _, w, _, _ in rows_w if t == 0)
    naive_diff = e_y_t1 - e_y_t0
    assert naive_diff > tau_dml  # naive holiday confounding severely overestimates markdown ATE!
    # Backdoor formula E_X[E[Y|T=1,X] - E[Y|T=0,X]] recovers true tau == 2 identically!
    ate_backdoor = Fraction(1, 2) * (Fraction(5) - Fraction(3)) + Fraction(1, 2) * (Fraction(15) - Fraction(13))
    assert ate_backdoor == tau_dml == Fraction(2)
    checks_passed += 1

    # Check 3: Orthogonal score immunity to first-order nuisance perturbation (Neyman orthogonality derivative == 0)
    eps = Fraction(1, 10)
    score_pert_l = sum(w * ((y - (lx + eps)) - tau_dml * (t - mx)) * (t - mx) for _, t, y, w, lx, mx in rows_w)
    assert score_pert_l == Fraction(0)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15411",
        "tau_dml": str(tau_dml),
        "naive_diff": str(naive_diff),
        "ate_backdoor": str(ate_backdoor),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
