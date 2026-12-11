"""Exact zero-float verifier for arXiv:2612.17339 (Exact Tverberg and Colorful Caratheodory)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:intro-threshold, eq:TR3, eq:TR7 dimension identities across (d, r)
    pairs = []
    for d in [1, 2, 3, 5]:
        for r in [2, 3, 4, 5]:
            n0 = (r - 1) * (d + 1) + 1
            if r == 2:
                assert n0 == d + 2
            big_d = (r - 1) * (d + 1)
            n_val = (r - 2) * n0
            big_n_tr7 = (r - 2) * ((r - 1) * (d + 1) + 1) - 1
            big_n_tr3 = big_d + (big_d + 1) * (r - 3)
            assert big_n_tr7 == n_val - 1 == big_n_tr3
            pairs.append((d, r, n0, big_n_tr7))
    checks_passed += 1

    # Check 2: Concrete Tverberg partition for d=2, r=3 (n0 = 2*3+1 = 7 points) & eq:TR8
    # 7 integer/rational points in R^2 whose 3-partition intersects at (0, 0)
    pts = [
        (Fraction(-1, 1), Fraction(0, 1)),
        (Fraction(1, 1), Fraction(0, 1)),
        (Fraction(0, 1), Fraction(-1, 1)),
        (Fraction(0, 1), Fraction(2, 1)),
        (Fraction(-2, 1), Fraction(-1, 1)),
        (Fraction(2, 1), Fraction(-1, 1)),
        (Fraction(0, 1), Fraction(1, 1)),
    ]
    parts = [
        [(0, Fraction(1, 2)), (1, Fraction(1, 2))],
        [(2, Fraction(2, 3)), (3, Fraction(1, 3))],
        [(4, Fraction(1, 4)), (5, Fraction(1, 4)), (6, Fraction(1, 2))],
    ]
    z_pts = []
    for part in parts:
        assert sum(lam for _, lam in part) == 1
        assert all(lam >= 0 for _, lam in part)
        zx = sum(lam * pts[idx][0] for idx, lam in part)
        zy = sum(lam * pts[idx][1] for idx, lam in part)
        z_pts.append((zx, zy))
        # eq:TR8 scaling by w_i = lam_i / r
        r_parts = len(parts)
        assert sum(Fraction(1, r_parts) * lam for _, lam in part) == Fraction(1, r_parts)
    assert z_pts == [(Fraction(0, 1), Fraction(0, 1))] * 3
    checks_passed += 1

    # Check 3: eq:TR1 vector-split height cancellation and Monte Carlo J-repetition boost
    m = 7
    a = [Fraction(2, 1), Fraction(-3, 1), Fraction(5, 2), Fraction(-1, 4), Fraction(1, 3), Fraction(4, 1), Fraction(-7, 2)]
    t1 = (a[0] - a[1], -(m - 2))
    t2 = (a[1] - a[0], -(m - 2))
    t3 = (Fraction(0, 1), 2 * (m - 2))
    u0 = (a[0] + a[1], m - 2)
    u_rest = [(ak, -1) for ak in a[2:]]
    assert (t1[0] + u0[0], t1[1] + u0[1]) == (2 * a[0], 0)
    assert (t2[0] + u0[0], t2[1] + u0[1]) == (2 * a[1], 0)
    for k_idx, uk in enumerate(u_rest):
        vec_x = t3[0] + 2 * (m - 2) * uk[0]
        vec_h = t3[1] + 2 * (m - 2) * uk[1]
        assert (vec_x, vec_h) == (2 * (m - 2) * a[2 + k_idx], 0)
    # 1/4 failure probability per trial drops below 1/100 by J=4 repetitions
    assert Fraction(1, 4) ** 4 == Fraction(1, 256) < Fraction(1, 100)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17339",
        "pairs_checked": len(pairs),
        "intersection": [str(c) for c in z_pts[0]],
        "fail_prob_j4": str(Fraction(1, 4) ** 4),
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
