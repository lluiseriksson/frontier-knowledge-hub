"""Exact zero-float verifier for arXiv:2612.08949 (SplatStamp 3DGS Watermarking)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Alpha-compositing convexity Y^tar = (1-A)*Y + A*T in [0, 1] & exact unmasked invariance (eq:stamp_target)
    ys = [Fraction(1, 5), Fraction(4, 5), Fraction(3, 10), Fraction(9, 10)]
    ts = [Fraction(3, 5), Fraction(1, 5), Fraction(7, 10), Fraction(2, 5)]
    alphas = [Fraction(0), Fraction(1), Fraction(1, 4), Fraction(3, 4)]
    for y, t, a in zip(ys, ts, alphas):
        y_tar = (Fraction(1) - a) * y + a * t
        assert Fraction(0) <= y_tar <= Fraction(1)
        assert y_tar - y == a * (t - y)
        assert min(y, t) <= y_tar <= max(y, t)
        if a == Fraction(0):
            assert y_tar == y
        if a == Fraction(1):
            assert y_tar == t
    checks_passed += 1

    # Check 2: Background boundary ring B_k = Q_k * (1 - A_k) disjoint support invariance A_k * B_k == 0 (eq:stamp_local_mask)
    a_bin = [0, 1, 1, 0, 0]
    q_exp = [1, 1, 1, 1, 0]
    b_ring = [q * (1 - a) for q, a in zip(q_exp, a_bin)]
    for a, b in zip(a_bin, b_ring):
        assert a * b == 0
    assert sum(a + b for a, b in zip(a_bin, b_ring)) == sum(q_exp)  # exact partition of expanded box Q_k when A <= Q!
    checks_passed += 1

    # Check 3: Clipped l_inf perturbation box feasibility X^s = clip(X + delta, 0, 1) (eq:stamp_budget, eq:stamp_inputs)
    eps = Fraction(1, 10)
    x_in = [Fraction(1, 20), Fraction(1, 2), Fraction(19, 20)]
    deltas = [Fraction(-1, 10), Fraction(3, 40), Fraction(1, 10)]
    for x, d in zip(x_in, deltas):
        assert abs(d) <= eps
        xs = min(Fraction(1), max(Fraction(0), x + d))
        assert Fraction(0) <= xs <= Fraction(1)
        assert abs(xs - x) <= eps
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08949",
        "checks": checks_passed,
        "b_ring": b_ring,
        "y_tar2": str((Fraction(1) - alphas[2]) * ys[2] + alphas[2] * ts[2]),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
