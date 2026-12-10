"""Exact zero-float verifier for arXiv:2612.15475 (CLEER-Text Inference Energy Estimation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Stage-1 weighted feature distance squared & quartic IDW energy estimator convex hull bounds (eq:stage1_dist, eq:stage1_est)
    weights = [Fraction(1), Fraction(1, 10), Fraction(1, 20)]
    q_feat = [Fraction(8), Fraction(4), Fraction(20)]
    proxies = [
        ([Fraction(7), Fraction(4), Fraction(20)], Fraction(30)),
        ([Fraction(9), Fraction(6), Fraction(20)], Fraction(42)),
        ([Fraction(8), Fraction(2), Fraction(40)], Fraction(36)),
    ]
    d2_list = [sum((w * (q - p_j)) ** 2 for w, q, p_j in zip(weights, q_feat, p_feat)) for p_feat, _ in proxies]
    # Exact distances squared: [1, 1 + 1/25 = 26/25, 1/25 + 1 = 26/25]
    assert d2_list == [Fraction(1), Fraction(26, 25), Fraction(26, 25)]
    inv_d4 = [Fraction(1) / (d2 * d2) for d2 in d2_list]
    norm_weights = [w / sum(inv_d4) for w in inv_d4]
    assert sum(norm_weights) == Fraction(1)
    n_hat = sum(nw * val for nw, (_, val) in zip(norm_weights, proxies))
    assert Fraction(30) <= n_hat <= Fraction(42)
    checks_passed += 1

    # Check 2: Normalized 5-proxy IDW aggregation & weighted power aggregation mean + variance (eq:idw, eq:power_agg)
    dists = [Fraction(1), Fraction(2), Fraction(2), Fraction(4), Fraction(4)]
    inv_d = [Fraction(1) / d for d in dists]
    sum_inv = sum(inv_d)
    idw_w = [x / sum_inv for x in inv_d]
    assert sum(idw_w) == Fraction(1)
    assert idw_w == [Fraction(2, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 10), Fraction(1, 10)]
    powers = [Fraction(200), Fraction(250), Fraction(240), Fraction(300), Fraction(320)]
    p_mean = sum(w * p for w, p in zip(idw_w, powers))
    assert p_mean == Fraction(240)
    p_var = sum(w * ((p - p_mean) ** 2) for w, p in zip(idw_w, powers))
    assert p_var > Fraction(0)
    checks_passed += 1

    # Check 3: Batch-size TPS inversion per-token energy conversion P_c = P_c^sys(B*) / B* (eq:inversion)
    b_star = Fraction(16)
    p_sys = Fraction(320)
    p_c = p_sys / b_star
    assert p_c == Fraction(20)
    assert p_c * b_star == p_sys
    checks_passed += 1

    cert = {
        "arxiv": "2612.15475",
        "n_hat": str(n_hat),
        "p_mean": str(p_mean),
        "p_var": str(p_var),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
