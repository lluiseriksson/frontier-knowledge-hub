"""Exact zero-float verifier for arXiv:2612.08379 (Budgeted Recursive Self-Improvement Carry-Forward)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Binary compound task success Y_j = 1{g_j and L_j and D_j} & expected reward J(B, H) (eq:task-score, eq:objective)
    # 5 tasks with boolean sub-gates
    subgates = [
        (True, True, True),
        (True, False, True),
        (True, True, True),
        (False, True, True),
        (True, True, True),
    ]
    y_vec = [1 if (g and l and d) else 0 for g, l, d in subgates]
    assert y_vec == [1, 0, 1, 0, 1] and sum(y_vec) == 3
    checks_passed += 1

    # Check 2: Carry-forward signed prefix balance D_i(h) = sum_{j=1}^h (Y^1_{ij} - Y^0_{ij}) & recovery times (eq:process-prefix, eq:process-event-times)
    y_keep = [0, 0, 1, 1, 1, 1]
    y_reset = [1, 0, 0, 0, 1, 0]
    diffs = [yk - yr for yk, yr in zip(y_keep, y_reset)]  # [-1, 0, +1, +1, 0, +1]
    prefixes = [sum(diffs[: h + 1]) for h in range(len(diffs))]  # [-1, -1, 0, 1, 1, 2]
    t_plus = next(j + 1 for j, d in enumerate(diffs) if d == 1)  # step 3 (1-indexed)
    t_minus = next(h + 1 for h, dsum in enumerate(prefixes) if dsum < 0)  # step 1
    t_rec = next(h + 1 for h, dsum in enumerate(prefixes) if (h + 1) > t_minus and dsum >= 0)  # step 3
    assert diffs == [-1, 0, 1, 1, 0, 1]
    assert prefixes == [-1, -1, 0, 1, 1, 2]
    assert t_minus == 1 and t_plus == 3 and t_rec == 3
    t_hat_g = Fraction(sum(diffs), len(diffs))
    assert t_hat_g == Fraction(1, 3) > 0
    checks_passed += 1

    # Check 3: Process ledger weighting conservation sum_k w^g_{kd} == 1 (eq:process-ledger)
    # 3 instances i, 2 groups k, counts L_{i,k}
    l_counts = [[3, 2], [4, 1], [1, 5]]
    totals_k = [sum(row[k] for row in l_counts) for k in range(2)]  # [8, 8]
    denom = sum(sum(row) for row in l_counts)  # 16
    w_k = [Fraction(tk, denom) for tk in totals_k]
    assert sum(w_k) == Fraction(1) and w_k == [Fraction(1, 2), Fraction(1, 2)]
    checks_passed += 1

    cert = {
        "arxiv": "2612.08379",
        "y_sum": sum(y_vec),
        "prefixes": prefixes,
        "t_rec": t_rec,
        "t_hat_g": str(t_hat_g),
        "w_k": [str(x) for x in w_k],
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
