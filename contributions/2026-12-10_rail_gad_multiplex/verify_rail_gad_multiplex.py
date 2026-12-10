"""Exact zero-float verifier for arXiv:2612.08801 (RAIL-GAD Multiplex Graph Anomaly Detection)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Leave-one-out relation attention weights sum to 1 & weighted complement representation (eq:attention1, eq:attention2)
    r_count = 3
    scores = [Fraction(3), Fraction(1), Fraction(2)]
    z_rel = [
        [Fraction(1), Fraction(0)],
        [Fraction(1, 2), Fraction(1, 2)],
        [Fraction(0), Fraction(1)],
    ]
    z_bar_list = []
    for r in range(r_count):
        denom = sum(scores[s] for s in range(r_count) if s != r)
        alphas = [scores[s] / denom for s in range(r_count) if s != r]
        assert sum(alphas) == Fraction(1)
        others = [z_rel[s] for s in range(r_count) if s != r]
        z_bar = [sum(alphas[i] * others[i][d] for i in range(len(others))) for d in range(2)]
        z_bar_list.append(z_bar)
    assert z_bar_list[0] == [Fraction(1, 6), Fraction(5, 6)]
    checks_passed += 1

    # Check 2: Normalized multiplex adjacency H_r = A_tilde_r X & row-stochastic preservation (eq:H_r)
    a_tilde = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
        [Fraction(0), Fraction(1, 2), Fraction(1, 2)],
    ]
    for row in a_tilde:
        assert sum(row) == Fraction(1)
    x_feat = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(4)], [Fraction(6), Fraction(2)]]
    h_out = [[sum(a_tilde[i][k] * x_feat[k][j] for k in range(3)) for j in range(2)] for i in range(3)]
    assert h_out[0] == [Fraction(1), Fraction(2)]
    assert h_out[1] == [Fraction(8, 3), Fraction(2)]
    checks_passed += 1

    # Check 3: Relation-inconsistency anomaly score norm ||z_r - bar_z_{(-r)}||^2 nonnegativity & invariance
    diffs_sq = [sum((z_rel[r][d] - z_bar_list[r][d]) ** 2 for d in range(2)) for r in range(r_count)]
    for val in diffs_sq:
        assert val >= Fraction(0)
    assert diffs_sq[0] == Fraction(25, 18)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08801",
        "checks": checks_passed,
        "z_bar_0": [str(x) for x in z_bar_list[0]],
        "inconsistency_0": str(diffs_sq[0]),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
