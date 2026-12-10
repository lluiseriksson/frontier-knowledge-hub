"""Exact zero-float verifier for arXiv:2612.09383 (Replay-Policy Curriculum)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: Exact centroid dispersion d_i = (1/(L+1)) sum ||x_t - x_bar||^2 = (1/(L+1)) sum ||x_t||^2 - ||x_bar||^2
    traj = [Fraction(1, 2), Fraction(3, 2), Fraction(2, 1), Fraction(4, 1)]  # L=3, L+1=4
    n = len(traj)
    x_bar = sum(traj) / n
    assert x_bar == Fraction(2, 1)
    d_direct = sum((x - x_bar) ** 2 for x in traj) / n
    d_parallel = sum(x * x for x in traj) / n - x_bar * x_bar
    assert d_direct == d_parallel and d_direct >= 0
    checks += 1

    # Check 2: Priority mixture P_{e,c} = 1/(1+lam) d_tilde + lam/(1+lam) q_tilde in [min, max]
    d_tilde = Fraction(3, 5)
    q_tilde = Fraction(9, 10)
    for lam in [Fraction(0), Fraction(1, 2), Fraction(2, 1), Fraction(5, 1)]:
        w1 = Fraction(1, 1) / (1 + lam)
        w2 = lam / (1 + lam)
        assert w1 + w2 == 1 and w1 >= 0 and w2 >= 0
        P_ec = w1 * d_tilde + w2 * q_tilde
        assert min(d_tilde, q_tilde) <= P_ec <= max(d_tilde, q_tilde)
    checks += 1

    # Check 3: Capped exponential curriculum schedule lam_{e, c+1} = min(lam_max, lam_{e, c} * alpha)
    # and rolling history window start k_e = max(1, e - H + 1)
    lam_max = Fraction(4, 1)
    alpha = Fraction(3, 2)
    lam = Fraction(1, 1)
    seq = [lam]
    for _ in range(5):
        lam = min(lam_max, lam * alpha)
        assert seq[-1] <= lam <= lam_max
        seq.append(lam)
    H = 4
    windows = [max(1, e - H + 1) for e in range(1, 8)]
    assert windows == [1, 1, 1, 1, 2, 3, 4]
    checks += 1

    payload = {
        "d_direct": str(d_direct),
        "P_lam2": str(Fraction(1, 3) * d_tilde + Fraction(2, 3) * q_tilde),
        "lam_5": str(seq[-1]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
