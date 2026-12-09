"""Exact-Q verifier for arXiv:2612.10961 (GUAVA ALS log-linear scaling fit & normal equations)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_als_fit(a: Fraction, b_m: Fraction, log_n: list[int], obs: list[Fraction]) -> dict[str, str]:
    assert len(log_n) == len(obs) and len(log_n) >= 2 and b_m != 0
    # 1D ALS exact optimizer g* = sum (obs_i - a) * (b_m * log_i) / sum (b_m * log_i)^2
    xs = [b_m * ln for ln in log_n]
    ys = [o - a for o in obs]
    s_xx = sum(x * x for x in xs)
    s_xy = sum(x * y for x, y in zip(xs, ys))
    s_yy = sum(y * y for y in ys)
    assert s_xx > 0
    g_star = s_xy / s_xx
    # Normal equation orthogonality sum x_i * (y_i - g* x_i) == 0
    grad = sum(x * (y - g_star * x) for x, y in zip(xs, ys))
    assert grad == 0
    loss_opt = sum((y - g_star * x) ** 2 for x, y in zip(xs, ys))
    # Exact Cauchy-Schwarz equivalence: s_xx * loss_opt == s_xx * s_yy - s_xy^2 >= 0
    assert s_xx * loss_opt == s_xx * s_yy - s_xy * s_xy >= 0
    return {"g_star": str(g_star), "loss_opt": str(loss_opt), "step_inc": str(g_star * b_m)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 1), [1, 2, 3], [Fraction(3, 2), Fraction(5, 2), Fraction(7, 2)]),
        (Fraction(0, 1), Fraction(2, 1), [1, 3], [Fraction(1, 1), Fraction(2, 1)]),
        (Fraction(1, 4), Fraction(3, 2), [0, 1, 2], [Fraction(1, 4), Fraction(7, 4), Fraction(13, 4)]),
    ]
    out = [check_als_fit(*c) for c in cases]
    assert out[0]["loss_opt"] == "0" and out[0]["g_star"] == "1"
    assert out[2]["loss_opt"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
