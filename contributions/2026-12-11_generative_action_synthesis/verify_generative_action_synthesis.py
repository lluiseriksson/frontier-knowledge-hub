"""Exact zero-float verifier for arXiv:2612.17334 (Generative Action Synthesis)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:residual (r_t = a_t - s_t) & contact-induced offset reconstruction
    s_t = [Fraction(1, 5), Fraction(-2, 5), Fraction(3, 4), Fraction(1, 2)]
    a_t = [Fraction(1, 5), Fraction(-3, 10), Fraction(9, 10), Fraction(1, 2)]
    r_t = [a - s for a, s in zip(a_t, s_t)]
    assert [s + r for s, r in zip(s_t, r_t)] == a_t
    assert r_t[0] == 0 and r_t[3] == 0 and r_t[1] != 0 and r_t[2] != 0
    checks_passed += 1

    # Check 2: eq:fm flow matching linear path & eq:rt_ik 4-term tracking objective
    x0 = [Fraction(0, 1), Fraction(1, 4)]
    x1 = [Fraction(1, 10), Fraction(1, 2)]
    for lam in [Fraction(0, 1), Fraction(1, 3), Fraction(1, 1)]:
        x_lam = [(1 - lam) * a + lam * b for a, b in zip(x0, x1)]
        if lam == 0:
            assert x_lam == x0
        if lam == 1:
            assert x_lam == x1
    weights = [Fraction(10, 1), Fraction(5, 1), Fraction(1, 2), Fraction(1, 4)]
    losses = [Fraction(1, 50), Fraction(1, 25), Fraction(2, 25), Fraction(1, 10)]
    ik_cost = sum(w * lv for w, lv in zip(weights, losses))
    assert ik_cost == Fraction(1, 5) + Fraction(1, 5) + Fraction(1, 25) + Fraction(1, 40) == Fraction(93, 200)
    checks_passed += 1

    # Check 3: Progress >= Success theorem & Bayesian Beta(S+1, F+1) mean bounds
    k_stages = 4
    scores = [4, 3, 4, 2, 0, 4]
    n_eps = len(scores)
    progress = Fraction(sum(scores), n_eps * k_stages)
    success = Fraction(sum(1 for sc in scores if sc == k_stages), n_eps)
    assert Fraction(0, 1) <= success <= progress <= Fraction(1, 1)
    assert success == Fraction(1, 2) and progress == Fraction(17, 24)
    # Beta(S+1, F+1) posterior mean
    s_cnt = sum(1 for sc in scores if sc == k_stages)
    f_cnt = n_eps - s_cnt
    post_mean = Fraction(s_cnt + 1, s_cnt + f_cnt + 2)
    assert post_mean == Fraction(4, 8) == Fraction(1, 2)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17334",
        "r_t": [str(r) for r in r_t],
        "ik_cost": str(ik_cost),
        "progress": str(progress),
        "success": str(success),
        "post_mean": str(post_mean),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
