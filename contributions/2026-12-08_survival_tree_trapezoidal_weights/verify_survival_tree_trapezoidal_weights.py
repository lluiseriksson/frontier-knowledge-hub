"""Zero-float exact rational verification for arXiv:2612.11676 (Survival Tree)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def trap_weights(taus: list[Fraction]) -> list[Fraction]:
    K = len(taus)
    denom = Fraction(2) * (taus[-1] - taus[0])
    alphas = [(taus[1] - taus[0]) / denom]
    for k in range(1, K - 1):
        alphas.append((taus[k + 1] - taus[k - 1]) / denom)
    alphas.append((taus[-1] - taus[-2]) / denom)
    return alphas


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    grids = [
        [Fraction(1), Fraction(4)],
        [Fraction(1), Fraction(3), Fraction(7), Fraction(10)],
        [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(7, 2), Fraction(6)],
    ]
    for taus in grids:
        alphas = trap_weights(taus)
        assert all(a > 0 for a in alphas)
        assert sum(alphas) == Fraction(1)
        checks += 1
        certs.append({"K": str(len(taus)), "a0": str(alphas[0]), "sum": str(sum(alphas))})

    # Optimal leaf cost identity sum_i w_i (z_i - y*)^2 = R - R^2 / W >= 0
    zs = [1, 0, 1, 1]
    ws = [Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(1)]
    W = sum(ws)
    R = sum(w * z for w, z in zip(ws, zs))
    y_star = R / W
    assert Fraction(0) <= y_star <= Fraction(1)
    quad_loss = sum(w * (Fraction(z) - y_star) ** 2 for w, z in zip(ws, zs))
    closed_loss = R - (R * R) / W
    assert quad_loss == closed_loss and quad_loss >= 0
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
