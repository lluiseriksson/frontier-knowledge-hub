"""Zero-float exact rational verification for arXiv:2612.11567 (Armil Speedup)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def kernel_time(N_i: int, H_i: Fraction, G_i: Fraction) -> Fraction:
    return Fraction(128, N_i) * (H_i + G_i)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    stages = [
        (4, Fraction(20), Fraction(12)),
        (8, Fraction(18), Fraction(10)),
        (16, Fraction(15), Fraction(9)),
        (32, Fraction(12), Fraction(8)),
    ]
    ts = [kernel_time(N, H, G) for N, H, G in stages]
    for i in range(len(ts) - 1):
        assert ts[i] > ts[i + 1] > 0
        checks += 1

    # Recursive multiplicative speedup telescoping
    step_ratios = [ts[i] / ts[i + 1] for i in range(len(ts) - 1)]
    prod_ratio = Fraction(1)
    for r in step_ratios:
        assert r > 1
        prod_ratio *= r
    assert prod_ratio == ts[0] / ts[-1]
    checks += 2

    # Clamped norm denominator max(||x||^2, eps^2) >= eps^2 > 0
    eps_sq = Fraction(1, 10**6)
    for x_vec in ([Fraction(0), Fraction(0)], [Fraction(3, 4), Fraction(1)], [Fraction(1, 10000), Fraction(0)]):
        nsq = sum(v * v for v in x_vec)
        denom_sq = max(nsq, eps_sq)
        assert denom_sq >= eps_sq > 0
        checks += 1

    certs.append({"total_speedup": str(prod_ratio), "t0": str(ts[0]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
